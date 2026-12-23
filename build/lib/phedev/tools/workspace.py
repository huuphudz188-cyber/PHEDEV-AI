"""Workspace-confined file tools, surgical patching, smart search, stack detection & build/test runner."""
from __future__ import annotations

import difflib
import fnmatch
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from phedev.search import fold_vietnamese

SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "target", "build",
        "dist", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".phedev_backups"}
SENSITIVE_SUFFIXES = (".pem", ".key", ".jks", ".keystore", ".p12")
MAX_FILE = 400_000

# name -> argv. Only these can be executed; there is no shell.
COMMANDS: dict[str, list[str]] = {
    # Python
    "pytest": [sys.executable, "-m", "pytest", "-q"],
    "unittest": [sys.executable, "-m", "unittest", "discover"],
    "compile": [sys.executable, "-m", "compileall", "-q", "."],
    "ruff": [sys.executable, "-m", "ruff", "check", "."],
    "mypy": [sys.executable, "-m", "mypy", "."],
    "pip-check": [sys.executable, "-m", "pip", "check"],
    "py-build": [sys.executable, "-m", "build"],
    # JavaScript / TypeScript / Node
    "npm-test": ["npm", "test"],
    "npm-build": ["npm", "run", "build"],
    "npm-lint": ["npm", "run", "lint"],
    "npm-typecheck": ["npm", "run", "typecheck"],
    "pnpm-test": ["pnpm", "test"],
    "pnpm-build": ["pnpm", "run", "build"],
    "tsc": ["npx", "--no-install", "tsc", "--noEmit"],
    # Rust
    "cargo-test": ["cargo", "test"],
    "cargo-check": ["cargo", "check"],
    "cargo-build": ["cargo", "build"],
    "cargo-clippy": ["cargo", "clippy", "--all-targets"],
    # Go
    "go-test": ["go", "test", "./..."],
    "go-build": ["go", "build", "./..."],
    "go-vet": ["go", "vet", "./..."],
    # Java / Kotlin / Android
    "gradle-test": ["gradle", "test"],
    "gradle-build": ["gradle", "assembleDebug"],
    "gradle-lint": ["gradle", "lint"],
    "mvn-test": ["mvn", "test"],
    "mvn-compile": ["mvn", "compile"],
    # C / C++
    "cmake-build": ["cmake", "--build", "build"],
    "ctest": ["ctest", "--test-dir", "build", "--output-on-failure"],
    # .NET
    "dotnet-test": ["dotnet", "test"],
    "dotnet-build": ["dotnet", "build"],
    # PHP
    "php-lint": ["php", "-l"],
}

# Only real behavioral test runners count as agent verification!
VERIFY_COMMANDS = {
    "pytest", "unittest", "npm-test", "pnpm-test", "cargo-test",
    "go-test", "gradle-test", "mvn-test", "ctest", "dotnet-test",
}

_SYMBOL_PATTERNS: dict[str, tuple[re.Pattern, ...]] = {
    ".py": (
        re.compile(r"^\s*(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\("),
        re.compile(r"^\s*class\s+([A-Za-z_]\w*)\b"),
    ),
    ".js": (
        re.compile(r"^\s*(?:export\s+)?(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\("),
        re.compile(r"^\s*(?:export\s+)?class\s+([A-Za-z_$][\w$]*)\b"),
        re.compile(r"^\s*(?:export\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>"),
    ),
    ".ts": (
        re.compile(r"^\s*(?:export\s+)?(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*[<(]"),
        re.compile(r"^\s*(?:export\s+)?(?:class|interface|type|enum)\s+([A-Za-z_$][\w$]*)\b"),
    ),
    ".rs": (
        re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?fn\s+([A-Za-z_]\w*)"),
        re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:struct|enum|trait|impl)\s+([A-Za-z_]\w*)"),
    ),
    ".go": (
        re.compile(r"^\s*func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)\s*\("),
        re.compile(r"^\s*type\s+([A-Za-z_]\w*)\s+(?:struct|interface)\b"),
    ),
    ".java": (
        re.compile(r"^\s*(?:public|private|protected)?\s*(?:static\s+)?(?:final\s+)?(?:class|interface|enum|record)\s+([A-Za-z_]\w*)"),
    ),
    ".kt": (
        re.compile(r"^\s*(?:suspend\s+)?(?:fun|class|interface|object|data\s+class)\s+([A-Za-z_]\w*)"),
    ),
    ".php": (
        re.compile(r"^\s*(?:public|private|protected)?\s*(?:static\s+)?function\s+([A-Za-z_]\w*)"),
        re.compile(r"^\s*(?:abstract\s+|final\s+)?(?:class|interface|trait)\s+([A-Za-z_]\w*)"),
    ),
    ".c": (re.compile(r"^\s*(?:struct|enum|typedef)\s+([A-Za-z_]\w*)"),),
    ".cpp": (re.compile(r"^\s*(?:class|struct|namespace|enum)\s+([A-Za-z_]\w*)"),),
    ".h": (re.compile(r"^\s*(?:class|struct|namespace|enum)\s+([A-Za-z_]\w*)"),),
}
_SYMBOL_PATTERNS[".tsx"] = _SYMBOL_PATTERNS[".ts"]
_SYMBOL_PATTERNS[".jsx"] = _SYMBOL_PATTERNS[".js"]
_SYMBOL_PATTERNS[".mjs"] = _SYMBOL_PATTERNS[".js"]
_SYMBOL_PATTERNS[".hpp"] = _SYMBOL_PATTERNS[".cpp"]

_DEF_HINT_RE = re.compile(r"^\s*(?:export\s+|pub\s+|async\s+|public\s+|private\s+|protected\s+)*(?:def|class|function|fn|func|struct|interface|enum|trait|type)\s+")


class ToolError(Exception):
    pass


class Workspace:
    def __init__(self, root: str | Path, backups: Path):
        self.root = Path(root).expanduser().resolve()
        if not self.root.is_dir():
            raise ToolError(f"Workspace is not a directory: {self.root}")
        self.backups = backups

    def path(self, relative: str) -> Path:
        target = (self.root / relative).resolve()
        if target != self.root and self.root not in target.parents:
            raise ToolError(f"Path escapes the workspace: {relative}")
        name = target.name.lower()
        if name == ".env" or name.startswith(".env.") or name.endswith(SENSITIVE_SUFFIXES):
            raise ToolError(f"Refusing to access a likely secret file: {relative}")
        if ".git" in target.relative_to(self.root).parts:
            raise ToolError("The .git directory is off limits")
        return target

    def files(self, limit: int = 500) -> list[str]:
        found: list[str] = []
        for base, dirs, names in os.walk(self.root):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            for name in sorted(names):
                found.append(Path(base, name).relative_to(self.root).as_posix())
                if len(found) >= limit:
                    return found
        return found

    def find_files(self, pattern: str, limit: int = 100) -> list[str]:
        """Find files by glob pattern, substring, or accent-insensitive fuzzy path match."""
        q = (pattern or "").strip()
        all_files = self.files(5000)
        if not q:
            return all_files[:limit]
        is_glob = any(ch in q for ch in "*?[]")
        scored: list[tuple[int, str]] = []
        qf = fold_vietnamese(q)
        for rel in all_files:
            rel_f = fold_vietnamese(rel)
            base_f = fold_vietnamese(Path(rel).name)
            if is_glob:
                if fnmatch.fnmatch(rel_f, qf) or fnmatch.fnmatch(base_f, qf):
                    scored.append((100 if fnmatch.fnmatch(base_f, qf) else 80, rel))
            else:
                if base_f == qf:
                    scored.append((120, rel))
                elif qf in base_f:
                    scored.append((90, rel))
                elif qf in rel_f:
                    scored.append((70, rel))
                else:
                    # Ordered token match for compact queries like "cliui" -> "cli/ui"
                    parts = [p for p in re.split(r"[\s/_.-]+", qf) if p]
                    if parts and all(p in rel_f for p in parts):
                        scored.append((50, rel))
        scored.sort(key=lambda x: (-x[0], len(x[1]), x[1]))
        return [rel for _, rel in scored[:limit]]

    def read(self, relative: str) -> str:
        target = self.path(relative)
        if not target.is_file():
            raise ToolError(f"No such file: {relative}")
        if target.stat().st_size > MAX_FILE:
            raise ToolError("File too large to read")
        try:
            return target.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ToolError("Not a UTF-8 text file") from exc

    def read_range(self, relative: str, start_line: int = 1, end_line: int = 200) -> str:
        """Read 1-indexed inclusive line slice with line numbers."""
        text = self.read(relative)
        lines = text.splitlines()
        total = len(lines)
        start = max(1, int(start_line))
        end = min(total, max(start, int(end_line)))
        out = [f"# {relative} (lines {start}-{end} of {total})"]
        for num in range(start, end + 1):
            out.append(f"{num:4d} | {lines[num - 1]}")
        return "\n".join(out)

    def _matches_glob(self, rel: str, glob_pat: str) -> bool:
        if not glob_pat:
            return True
        g = glob_pat.lower()
        rel_l = rel.lower()
        return fnmatch.fnmatch(rel_l, g) or fnmatch.fnmatch(Path(rel).name.lower(), g)

    def search(self, text: str, limit: int = 50, *, regex: bool = False,
               glob: str = "", context: int = 0, case_sensitive: bool = False) -> list[str]:
        """Ranked workspace search supporting regex, glob filters, context lines & definition boosting."""
        query = (text or "").strip()
        if not query:
            return []
        flags = 0 if case_sensitive else re.IGNORECASE
        if regex:
            try:
                pattern = re.compile(query, flags)
            except re.error as exc:
                raise ToolError(f"Invalid regex: {exc}") from exc
        else:
            q_cmp = query if case_sensitive else query.lower()
            q_fold = fold_vietnamese(query)
            word_re = re.compile(rf"(?<!\w){re.escape(query)}(?!\w)", flags)

        scored: list[tuple[float, str, int, str]] = []
        ctx = max(0, min(int(context), 3))
        for name in self.files(5000):
            if not self._matches_glob(name, glob):
                continue
            try:
                content = self.read(name)
            except (ToolError, OSError):
                continue
            lines = content.splitlines()
            for idx, line in enumerate(lines):
                matched = False
                score = 0.0
                if regex:
                    if pattern.search(line):
                        matched = True
                        score = 4.0
                else:
                    hay = line if case_sensitive else line.lower()
                    if q_cmp in hay:
                        matched = True
                        score = 6.0 if word_re.search(line) else 3.5
                    elif not case_sensitive and q_fold and q_fold in fold_vietnamese(line):
                        matched = True
                        score = 2.8
                if not matched:
                    continue
                if _DEF_HINT_RE.match(line):
                    score += 3.0
                if "test" in name.lower():
                    score -= 0.4
                snippet = f"{name}:{idx + 1}: {line.strip()[:200]}"
                if ctx > 0:
                    pre = [f"  {name}:{j + 1}: {lines[j].strip()[:160]}"
                           for j in range(max(0, idx - ctx), idx)]
                    post = [f"  {name}:{j + 1}: {lines[j].strip()[:160]}"
                            for j in range(idx + 1, min(len(lines), idx + 1 + ctx))]
                    snippet = "\n".join(pre + [snippet] + post)
                scored.append((score, name, idx + 1, snippet))
        scored.sort(key=lambda item: (-item[0], item[1], item[2]))
        return [item[3] for item in scored[:limit]]

    def find_symbols(self, query: str = "", limit: int = 30, glob: str = "") -> list[str]:
        """Locate class/function/interface/method definitions across common languages."""
        q_fold = fold_vietnamese((query or "").strip())
        hits: list[tuple[int, str, int, str]] = []
        for name in self.files(5000):
            if not self._matches_glob(name, glob):
                continue
            pats = _SYMBOL_PATTERNS.get(Path(name).suffix.lower())
            if not pats:
                continue
            try:
                content = self.read(name)
            except (ToolError, OSError):
                continue
            for lineno, line in enumerate(content.splitlines(), 1):
                for pat in pats:
                    m = pat.match(line)
                    if not m:
                        continue
                    sym = m.group(1)
                    sym_f = fold_vietnamese(sym)
                    if not q_fold:
                        score = 1
                    elif sym_f == q_fold:
                        score = 100
                    elif sym_f.startswith(q_fold):
                        score = 70
                    elif q_fold in sym_f:
                        score = 40
                    else:
                        continue
                    hits.append((score, name, lineno, f"{name}:{lineno}: {sym}  |  {line.strip()[:140]}"))
                    break
        hits.sort(key=lambda item: (-item[0], item[1], item[2]))
        return [item[3] for item in hits[:limit]]

    def detect_stack(self) -> dict:
        """Inspect manifests & files to identify project languages, frameworks, and runnable commands."""
        all_files = self.files(2000)
        names = {Path(p).name.lower() for p in all_files}
        exts = {Path(p).suffix.lower() for p in all_files}
        manifests: list[str] = []
        languages: list[str] = []
        suggested_tests: list[str] = []
        suggested_checks: list[str] = []

        def add_unique(target: list[str], item: str) -> None:
            if item not in target:
                target.append(item)

        if "pyproject.toml" in names or "requirements.txt" in names or "setup.py" in names or ".py" in exts:
            add_unique(languages, "python")
            for mf in ("pyproject.toml", "requirements.txt", "setup.py"):
                if mf in names:
                    add_unique(manifests, mf)
            add_unique(suggested_tests, "pytest")
            add_unique(suggested_tests, "unittest")
            add_unique(suggested_checks, "compile")
            add_unique(suggested_checks, "ruff")
            add_unique(suggested_checks, "mypy")
            add_unique(suggested_checks, "pip-check")

        if "package.json" in names or ".js" in exts or ".ts" in exts or ".tsx" in exts:
            add_unique(languages, "typescript" if (".ts" in exts or ".tsx" in exts or "tsconfig.json" in names) else "javascript")
            if "package.json" in names:
                add_unique(manifests, "package.json")
            if "tsconfig.json" in names:
                add_unique(manifests, "tsconfig.json")
                add_unique(suggested_checks, "tsc")
            add_unique(suggested_tests, "npm-test")
            add_unique(suggested_checks, "npm-build")
            add_unique(suggested_checks, "npm-lint")
            if "pnpm-lock.yaml" in names:
                add_unique(suggested_tests, "pnpm-test")
                add_unique(suggested_checks, "pnpm-build")

        if "cargo.toml" in names or ".rs" in exts:
            add_unique(languages, "rust")
            if "cargo.toml" in names:
                add_unique(manifests, "Cargo.toml")
            add_unique(suggested_tests, "cargo-test")
            add_unique(suggested_checks, "cargo-check")
            add_unique(suggested_checks, "cargo-clippy")
            add_unique(suggested_checks, "cargo-build")

        if "go.mod" in names or ".go" in exts:
            add_unique(languages, "go")
            if "go.mod" in names:
                add_unique(manifests, "go.mod")
            add_unique(suggested_tests, "go-test")
            add_unique(suggested_checks, "go-vet")
            add_unique(suggested_checks, "go-build")

        if "androidmanifest.xml" in names or "build.gradle" in names or "build.gradle.kts" in names:
            add_unique(languages, "android" if "androidmanifest.xml" in names else "java/kotlin")
            for mf in ("AndroidManifest.xml", "build.gradle", "build.gradle.kts"):
                if mf.lower() in names:
                    add_unique(manifests, mf)
            add_unique(suggested_tests, "gradle-test")
            add_unique(suggested_checks, "gradle-build")
            add_unique(suggested_checks, "gradle-lint")

        if "pom.xml" in names:
            add_unique(languages, "java")
            add_unique(manifests, "pom.xml")
            add_unique(suggested_tests, "mvn-test")
            add_unique(suggested_checks, "mvn-compile")

        if "cmakelists.txt" in names or ".cpp" in exts or ".c" in exts:
            add_unique(languages, "c/c++")
            if "cmakelists.txt" in names:
                add_unique(manifests, "CMakeLists.txt")
            add_unique(suggested_checks, "cmake-build")
            add_unique(suggested_tests, "ctest")

        if any(n.endswith(".csproj") for n in names):
            add_unique(languages, "dotnet")
            add_unique(suggested_tests, "dotnet-test")
            add_unique(suggested_checks, "dotnet-build")

        if "composer.json" in names or ".php" in exts:
            add_unique(languages, "php")
            if "composer.json" in names:
                add_unique(manifests, "composer.json")
            add_unique(suggested_checks, "php-lint")

        def available(cmd_name: str) -> bool:
            argv = COMMANDS.get(cmd_name)
            return bool(argv and shutil.which(argv[0]))

        avail_tests = [c for c in suggested_tests if available(c)]
        avail_checks = [c for c in suggested_checks if available(c)]
        test_files = [p for p in all_files if "test" in Path(p).name.lower() or p.startswith("tests/")]
        recommended = (avail_tests + avail_checks)[0] if (avail_tests or avail_checks) else ""
        return {
            "languages": languages or ["unknown"],
            "manifests": manifests,
            "file_count": len(all_files),
            "test_files": len(test_files),
            "available_tests": avail_tests,
            "available_checks": avail_checks,
            "suggested_tests": suggested_tests,
            "suggested_checks": suggested_checks,
            "recommended": recommended,
        }

    def diff(self, relative: str, content: str) -> str:
        target = self.path(relative)
        old = self.read(relative) if target.exists() else ""
        return "".join(difflib.unified_diff(old.splitlines(True), content.splitlines(True),
                                            "a/" + relative, "b/" + relative))

    def prepare_patch(self, relative: str, old: str, new: str) -> tuple[str, str]:
        """Compute patched full content via unique exact replacement and return (new_content, diff)."""
        if not old:
            raise ToolError("patch_file requires non-empty 'old' text")
        current = self.read(relative)
        count = current.count(old)
        if count == 0:
            raise ToolError(f"Target snippet not found in {relative}; read the exact lines first")
        if count > 1:
            raise ToolError(f"Target snippet matched {count} places in {relative}; include more context")
        updated = current.replace(old, new, 1)
        return updated, self.diff(relative, updated)

    def write(self, relative: str, content: str) -> str:
        """Write after copying any existing file into the backup folder."""
        target = self.path(relative)
        backup = ""
        if target.is_file():
            dest = self.backups / f"{time.time_ns()}" / target.relative_to(self.root)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, dest)
            backup = str(dest)
        target.parent.mkdir(parents=True, exist_ok=True)
        temp = target.with_name(target.name + ".phedev-tmp")
        temp.write_bytes(content.encode("utf-8"))
        if target.is_file():
            shutil.copymode(target, temp)
        os.replace(temp, target)
        return backup

    def run(self, name: str, timeout: int = 120) -> dict:
        """Running build/test commands executes project code: this is NOT an OS-level sandbox."""
        if name not in COMMANDS:
            raise ToolError(f"Command not allowed. Choose from: {', '.join(COMMANDS)}")
        argv = list(COMMANDS[name])
        exe = shutil.which(argv[0])
        if not exe:
            raise ToolError(f"{argv[0]} is not installed")
        argv[0] = exe
        env = {k: v for k, v in os.environ.items()
               if not any(s in k.upper() for s in ("KEY", "TOKEN", "SECRET", "PASSW"))}
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        try:
            done = subprocess.run(argv, cwd=self.root, capture_output=True, text=True,
                                  errors="replace", timeout=timeout, env=env)
        except subprocess.TimeoutExpired:
            return {"command": name, "exit_code": -1, "output": f"Timed out after {timeout}s",
                    "counts_as_verify": name in VERIFY_COMMANDS}
        return {"command": name, "exit_code": done.returncode,
                "output": (done.stdout + done.stderr)[-6000:],
                "counts_as_verify": name in VERIFY_COMMANDS}
