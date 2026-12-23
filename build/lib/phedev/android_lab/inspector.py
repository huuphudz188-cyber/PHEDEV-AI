"""ApkInspector, JadxIntegration, Java/Kotlin/Smali analyzers and ReportGenerator.

Static analysis only, for apps you are authorised to assess. Nothing is executed,
no protection is bypassed and no secrets are harvested.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

from phedev.android_lab import axml, dex

MAX_APK = 512 * 2**20
MAX_ENTRY = 64 * 2**20
MAX_TOTAL_DEX = 256 * 2**20
COMPONENTS = ("activity", "activity-alias", "service", "receiver", "provider")
RISKY = {"READ_SMS", "SEND_SMS", "RECEIVE_SMS", "READ_CONTACTS", "RECORD_AUDIO", "CAMERA",
         "ACCESS_FINE_LOCATION", "READ_CALL_LOG", "SYSTEM_ALERT_WINDOW",
         "REQUEST_INSTALL_PACKAGES", "MANAGE_EXTERNAL_STORAGE"}
CODE_RULES = [
    ("Empty catch block hides failures", r"catch\s*\([^)]*\)\s*\{\s*\}"),
    ("String compared with == (Java compares references)", r'(?:==|!=)\s*"[^"\n]*"'),
    ("JavaScript enabled in a WebView", r"setJavaScriptEnabled\(\s*true\s*\)"),
    ("JavaScript interface exposed", r"addJavascriptInterface\("),
    ("Hostname verification accepts everything", r"verify\([^)]*SSLSession[^)]*\)\s*\{\s*return true;"),
    ("Certificate check body is empty", r"checkServerTrusted\([^)]*\)[^{;]*\{\s*\}"),
    ("World-readable/writable file mode", r"MODE_WORLD_(?:READ|WRITE)ABLE"),
    ("ECB cipher mode", r'"(?:AES|DES)/ECB'),
]


def inspect(path: str | Path) -> dict:
    path = Path(path)
    if not path.is_file():
        raise ValueError(f"APK not found: {path}")
    if path.stat().st_size > MAX_APK:
        raise ValueError("APK is larger than the 512 MB limit")
    with path.open("rb") as fh:
        digest = hashlib.sha256()
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    try:
        archive = zipfile.ZipFile(path)
    except zipfile.BadZipFile as exc:
        raise ValueError("Not a ZIP/APK file") from exc
    report = {"file": path.name, "size": path.stat().st_size, "sha256": digest.hexdigest(),
              "package": "", "version": "", "min_sdk": "", "target_sdk": "",
              "permissions": [], "components": [], "dex": {}, "classes": {},
              "resources": [], "assets": [], "native_libs": [], "findings": [], "errors": []}

    def finding(severity: str, title: str, evidence: str) -> None:
        report["findings"].append({"severity": severity, "title": title, "evidence": evidence})

    with archive:
        infos = archive.infolist()
        if len(infos) > 100_000:
            raise ValueError("Too many entries in APK")
        dex_total = 0
        for info in infos:
            name = info.filename
            if name.startswith("res/"):
                report["resources"].append(name)
            elif name.startswith("assets/"):
                report["assets"].append(name)
            elif name.startswith("lib/") and name.endswith(".so"):
                report["native_libs"].append(name)
            is_dex = re.fullmatch(r"classes\d*\.dex", name)
            if not (is_dex or name == "AndroidManifest.xml"):
                continue
            if info.file_size > MAX_ENTRY:
                report["errors"].append(f"{name}: skipped, too large")
                continue
            try:
                if is_dex:
                    dex_total += info.file_size
                    if dex_total > MAX_TOTAL_DEX:
                        report["errors"].append(f"{name}: skipped, DEX budget exceeded")
                        continue
                    parsed = dex.parse(archive.read(info))
                    report["dex"][name] = {"classes": len(parsed["classes"]),
                                           "method_refs": parsed["method_refs"]}
                    report["classes"].update(parsed["classes"])
                else:
                    _manifest(axml.parse(archive.read(info)), report, finding)
            except (ValueError, RuntimeError, zipfile.BadZipFile, NotImplementedError) as exc:
                report["errors"].append(f"{name}: {exc}")
        if "AndroidManifest.xml" not in archive.namelist():
            report["errors"].append("AndroidManifest.xml is missing")
    return report


def _manifest(root, report: dict, finding) -> None:
    report["package"] = root.get("package", "")
    report["version"] = root.get("android:versionName", "")
    sdk = root.find("uses-sdk")
    if sdk is not None:
        report["min_sdk"] = sdk.get("android:minSdkVersion", "")
        report["target_sdk"] = sdk.get("android:targetSdkVersion", "")
    for item in root.findall("uses-permission"):
        name = item.get("android:name", "")
        report["permissions"].append(name)
        if name.rsplit(".", 1)[-1] in RISKY:
            finding("info", "Sensitive permission requested", name)
    app = root.find("application")
    if app is None:
        return
    for attr, severity, title in (("debuggable", "high", "Application is debuggable"),
                                  ("usesCleartextTraffic", "medium", "Cleartext traffic allowed"),
                                  ("allowBackup", "low", "Backup is allowed")):
        if app.get("android:" + attr) == "true":
            finding(severity, title, f"<application android:{attr}=true>")
    for item in app:
        if item.tag not in COMPONENTS:
            continue
        name = item.get("android:name", "")
        exported = item.get("android:exported", "")
        launcher = any(c.get("android:name") == "android.intent.category.LAUNCHER"
                       for c in item.iter("category"))
        report["components"].append({"type": item.tag, "name": name,
                                     "exported": exported or "unspecified"})
        if exported == "true" and not item.get("android:permission") and not launcher:
            finding("medium", "Exported component without permission", f"{item.tag} {name}")


def search_symbols(report: dict, query: str, limit: int = 100) -> list[str]:
    q, hits = query.lower(), []
    for cls, methods in report["classes"].items():
        if q in cls.lower():
            hits.append(cls)
        hits += [f"{cls}#{m}" for m in methods if q in m.lower()]
        if len(hits) >= limit:
            break
    return hits[:limit]


def decompile(apk: str | Path, out: Path, jadx: str = "", timeout: int = 600) -> dict:
    exe = jadx or shutil.which("jadx")
    if not exe or not Path(exe).is_file():
        return {"ok": False, "message": "JADX not found (set: phedev config jadx <path>)"}
    out.mkdir(parents=True, exist_ok=True)
    try:
        done = subprocess.run([exe, "-d", str(out), str(Path(apk).resolve())],
                              capture_output=True, text=True, errors="replace", timeout=timeout)
    except (subprocess.TimeoutExpired, OSError) as exc:
        return {"ok": False, "message": f"JADX failed: {type(exc).__name__}"}
    sources = sum(1 for _ in out.rglob("*.java"))
    message = (done.stdout + done.stderr)[-1500:]
    return {"ok": done.returncode == 0, "partial": done.returncode != 0 and sources > 0,
            "sources": sources, "output": str(out), "message": message}


def analyze_sources(root: Path, limit: int = 200) -> list[dict]:
    """Heuristic review of .java/.kt files. Hits need manual confirmation."""
    hits = []
    for path in sorted(root.rglob("*")):
        if path.suffix not in (".java", ".kt") or not path.is_file() or path.stat().st_size > 2**20:
            continue
        text = path.read_text("utf-8", "replace")
        for title, pattern in CODE_RULES:
            for match in re.finditer(pattern, text):
                line = text.count("\n", 0, match.start()) + 1
                hits.append({"severity": "review", "title": title,
                             "evidence": f"{path.relative_to(root).as_posix()}:{line}"})
                if len(hits) >= limit:
                    return hits
    return hits


def analyze_smali(root: Path) -> dict:
    """Summarise .smali files produced by baksmali/apktool."""
    result = {}
    for path in sorted(root.rglob("*.smali"))[:20000]:
        text = path.read_text("utf-8", "replace")
        cls = re.search(r"^\.class\s+.*?L([^;]+);", text, re.M)
        if cls:
            result[cls.group(1).replace("/", ".")] = {
                "methods": re.findall(r"^\.method\s+.*?([\w$<>-]+)\(", text, re.M),
                "invokes": len(re.findall(r"^\s*invoke-", text, re.M))}
    return result


def _clean(value: str) -> str:
    """APK strings are untrusted: keep them from forming Markdown/HTML."""
    return re.sub(r"([\\`*_\[\]<>|#])", r"\\\1", re.sub(r"[\r\n]+", " ", str(value)))


def markdown(report: dict) -> str:
    lines = [f"# APK report: {_clean(report['file'])}", "",
             f"- SHA-256: `{report['sha256']}`", f"- Size: {report['size']} bytes",
             f"- Package: {_clean(report['package'])}  Version: {_clean(report['version'])}",
             f"- minSdk/targetSdk: {_clean(report['min_sdk'])}/{_clean(report['target_sdk'])}",
             "", "## Findings (static heuristics, verify manually)"]
    lines += [f"- **{f['severity']}** {_clean(f['title'])}: {_clean(f['evidence'])}"
              for f in report["findings"]] or ["- No rule matched. This does not prove safety."]
    for title, items in (("Permissions", report["permissions"]),
                         ("Components", [f"{c['type']} {c['name']} (exported={c['exported']})"
                                         for c in report["components"]]),
                         ("DEX", [f"{k}: {v['classes']} classes, {v['method_refs']} method refs"
                                  for k, v in report["dex"].items()]),
                         ("Native libraries", report["native_libs"]),
                         ("Assets", report["assets"]), ("Resources", report["resources"]),
                         ("Classes", list(report["classes"])), ("Errors", report["errors"])):
        lines += ["", f"## {title} ({len(items)})"] + [f"- {_clean(i)}" for i in items[:200]]
        if len(items) > 200:
            lines.append(f"- ... {len(items) - 200} more omitted")
    return "\n".join(lines) + "\n"
