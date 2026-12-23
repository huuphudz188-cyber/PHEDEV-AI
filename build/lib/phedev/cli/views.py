"""Shared rich CLI views used by both one-shot commands and the interactive REPL."""
from __future__ import annotations

import json
import shutil
import sys
import time
from collections.abc import Callable
from pathlib import Path

import httpx

from phedev import config
from phedev.android_lab import inspector
from phedev.cli import theme, widgets
from phedev.cli.markdown import StreamMarkdownRenderer, render_markdown
from phedev.engine import hardware
from phedev.engine.models import ModelManager
from phedev.skills.router import SkillRegistry


def _fmt_uptime(seconds: int) -> str:
    h, rem = divmod(max(0, int(seconds)), 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}h {m}m {s}s"
    if m:
        return f"{m}m {s}s"
    return f"{s}s"


def _fmt_size(num_bytes: int) -> str:
    mb = num_bytes / (1024 * 1024)
    if mb >= 1024:
        return f"{mb / 1024:.2f} GB"
    return f"{mb:.0f} MB"


def stream_chat(make_client: Callable[[], httpx.Client], session: str, text: str,
                model: str | None = None, stream=None) -> str:
    """Stream /api/chat with live spinner + progressive Markdown rendering."""
    out = stream if stream is not None else sys.stdout
    body: dict = {"messages": [{"role": "user", "content": text}], "session_id": session, "stream": True}
    if model:
        body["model"] = model
    spinner = widgets.Spinner("Thinking...", color="gold", stream=out)
    renderer = StreamMarkdownRenderer(stream=out, indent="  ")
    collected: list[str] = []
    started = time.monotonic()
    first_token = False
    try:
        spinner.start()
        with make_client() as http, http.stream("POST", "/api/chat", json=body) as response:
            if response.status_code != 200:
                spinner.stop()
                response.read()
                raise RuntimeError(f"HTTP {response.status_code}: {response.text[:600]}")
            for line in response.iter_lines():
                if not line.startswith("data: "):
                    continue
                payload = line[6:]
                if payload == "[DONE]":
                    break
                event = json.loads(payload)
                if "error" in event:
                    spinner.stop()
                    raise RuntimeError(event["error"])
                chunk = event.get("message", {}).get("content", "")
                if chunk:
                    if not first_token:
                        spinner.stop()
                        out.write(f"\n  {theme.style(theme.glyph('spark') + ' PHEDEV', fg='gold_hi', bold=True)}\n")
                        first_token = True
                    collected.append(chunk)
                    renderer.feed(chunk)
        spinner.stop()
        if first_token:
            renderer.finish()
            elapsed = time.monotonic() - started
            chars = len("".join(collected))
            out.write(f"  {theme.fg(f'{chars} chars • {elapsed:.1f}s', 'dim')}\n\n")
        else:
            out.write(f"\n  {theme.muted('(empty response)')}\n\n")
        return "".join(collected)
    except KeyboardInterrupt:
        spinner.stop()
        if first_token:
            renderer.finish()
        out.write(f"\n  {theme.warn('Generation stopped.')}\n\n")
        return "".join(collected)


def render_models(models_root: Path, default_model: str = "", active_model: str = "") -> str:
    manager = ModelManager(models_root)
    items = manager.list()
    if not items:
        return widgets.panel(
            [
                f"No GGUF models found in {theme.cyan(str(models_root))}",
                "",
                f"Copy a {theme.gold('.gguf')} file into {theme.muted('models/<coding|general|reasoning|android|lightweight>/')}",
                f"or run: {theme.gold('phedev pull hf:owner/repo/model.gguf --category coding')}",
            ],
            title="MODELS",
            border_color="amber",
            title_color="amber",
            icon=theme.glyph("info"),
        )
    cat_color = {
        "coding": "cyan", "reasoning": "violet", "android": "emerald",
        "lightweight": "gold", "general": "soft",
    }
    rows = []
    for m in items:
        is_def = m.name == default_model
        is_act = bool(active_model and m.name == active_model)
        mark = (theme.gold(theme.glyph("star"), bold=True) if is_def
                else (theme.ok(theme.glyph("dot")) if is_act else theme.fg(" ", "dim")))
        name_s = theme.style(m.name, fg="gold_hi" if is_def else "text", bold=is_def)
        if is_act:
            name_s += " " + widgets.badge("LOADED", "emerald", "pill_ok", bold=False)
        cat_s = theme.fg(m.category, cat_color.get(m.category, "soft"))
        quant_s = widgets.badge(m.quantization, "cyan", "pill_cyan", bold=False)
        size_s = theme.fg(_fmt_size(m.size), "soft")
        rows.append([mark, name_s, cat_s, quant_s, size_s])
    return widgets.table(
        ["", "MODEL", "CATEGORY", "QUANT", "SIZE"],
        rows,
        alignments=["center", "left", "left", "left", "right"],
        title=f"GGUF MODELS ({len(items)})",
        footer=f"{theme.glyph('star')} = default  •  switch with: phedev use <model>",
    )


def render_skills(query: str | None = None, limit: int = 10) -> str:
    registry = SkillRegistry(Path(__file__).resolve().parents[1] / "skills" / "library")
    if query:
        found = registry.route(query, limit)
        title = f"MATCHED SKILLS FOR {query!r} ({len(found)})"
    else:
        found = list(registry.skills.values())
        title = f"SKILL LIBRARY ({len(found)})"
    if not found:
        return theme.muted(f"  No skills matched {query!r}.")
    # In non-TTY mode (e.g. scripts / tests), emit clean unboxed lines containing exact skill names
    if not theme.color_enabled():
        lines = [f"{s.name:36} {s.description}" for s in found]
        lines.append(f"{len(found)} skill(s)")
        return "\n".join(lines)
    rows = []
    for s in found:
        rows.append([
            theme.gold(s.name, bold=True),
            theme.violet(s.category),
            theme.fg(s.description, "soft"),
        ])
    return widgets.table(
        ["SKILL", "CATEGORY", "DESCRIPTION"],
        rows,
        title=title,
        footer=f"{len(found)} skill(s)  •  inspect any skill with /skill <name>",
    )


def render_skill_detail(name: str) -> str:
    registry = SkillRegistry(Path(__file__).resolve().parents[1] / "skills" / "library")
    skill = registry.skills.get(name)
    if not skill:
        # Suggest partial matches
        matches = [k for k in registry.skills if name.lower() in k.lower()][:8]
        hint = f"  Did you mean: {', '.join(theme.gold(m) for m in matches)}" if matches else ""
        return f"  {theme.err(f'Unknown skill: {name}')}\n{hint}"
    header = widgets.panel(
        [
            f"{theme.muted('Category:')} {theme.violet(skill.category, bold=True)}   "
            f"{theme.muted('Keywords:')} {theme.cyan(', '.join(skill.keywords[:10]) or '-')}",
            f"{theme.fg(skill.description, 'soft')}",
        ],
        title=skill.name,
        border_color="gold_lo",
        title_color="gold_hi",
        icon=theme.glyph("spark"),
    )
    body = render_markdown(skill.body(), indent="  ")
    return header + "\n\n" + body


def render_status(data: dict) -> str:
    uptime = _fmt_uptime(data.get("uptime", 0))
    ram_total = data.get("ram_total", 0) / (1024 ** 3)
    ram_free = data.get("ram_free", 0) / (1024 ** 3)
    ram_used = max(0.0, ram_total - ram_free)
    gpu = data.get("gpu") or "none detected"
    eng = data.get("engine") or {}
    loaded = bool(eng.get("loaded"))
    model_name = eng.get("model") or eng.get("name") or "(none)"
    state_b = (widgets.badge(f"{theme.glyph('dot')} MODEL LOADED", "emerald", "pill_ok")
               if loaded else widgets.badge(f"{theme.glyph('ring')} IDLE", "muted", "surface"))
    lines = [
        f"{widgets.badge(theme.glyph('dot') + ' ONLINE', 'emerald', 'pill_ok')}  {state_b}   "
        f"{theme.muted('Uptime:')} {theme.fg(uptime, 'text', bold=True)}",
        "",
        f"{theme.muted('Active model:')} {theme.gold(str(model_name), bold=True)}",
        f"{theme.muted('GPU:')}          {theme.cyan(str(gpu))}",
    ]
    if eng.get("context"):
        lines.append(f"{theme.muted('Context:')}      {theme.fg(str(eng['context']), 'soft')}")
    if ram_total > 0:
        lines.append("")
        lines.append(widgets.gauge("RAM", ram_used, ram_total, width=28, unit="GB", label_width=6))
    return widgets.panel(lines, title="SERVER TELEMETRY", border_color="border",
                         title_color="gold", icon=theme.glyph("bolt"))


def render_doctor(cfg: config.Config, server_online: bool) -> tuple[str, int]:
    models = ModelManager(config.home() / "models").list()
    binary = cfg.llama_server or shutil.which("llama-server")
    jadx_bin = cfg.jadx or shutil.which("jadx")
    checks = [
        ("Python >= 3.11", sys.version_info >= (3, 11), sys.version.split()[0], True),
        ("llama-server", bool(binary and Path(binary).is_file()), binary or "not found", True),
        ("GGUF model", bool(models), f"{len(models)} installed", True),
        ("JADX (optional)", bool(jadx_bin), jadx_bin or "not in PATH", False),
        ("Server running", server_online, f"http://{cfg.host}:{cfg.port}", False),
    ]
    lines = []
    for name, ok, detail, required in checks:
        if ok:
            mark = widgets.badge(f"{theme.glyph('check')} OK", "emerald", "pill_ok")
        elif required:
            mark = widgets.badge(f"{theme.glyph('cross')} NO", "coral", "pill_err")
        else:
            mark = widgets.badge(f"{theme.glyph('ring')} --", "amber", "pill_amb")
        lines.append(f"{mark}  {theme.pad_ansi(theme.fg(name, 'text', bold=ok), 18)}  {theme.muted(str(detail))}")
    hint = hardware.suggest()
    ram_total = hint["ram_total"] / (1024 ** 3)
    ram_free = hint["ram_free"] / (1024 ** 3)
    panel_w = theme.term_width()
    lines.append("")
    lines.append(widgets.hr("Hardware", color="border", width=max(24, panel_w - 4)))
    lines.append(f"{theme.muted('Platform:')} {theme.cyan(config.platform_name())}   "
                 f"{theme.muted('Cores:')} {theme.fg(str(hint['cores']), 'text', bold=True)}   "
                 f"{theme.muted('Suggested ctx:')} {theme.gold(str(hint['context']), bold=True)}")
    lines.append(f"{theme.muted('GPU:')} {theme.fg(hint['gpu'] or 'none detected', 'soft')}")
    if ram_total > 0:
        lines.append(widgets.gauge("RAM", max(0.0, ram_total - ram_free), ram_total,
                                   width=26, unit="GB", label_width=6))
    panel_text = widgets.panel(lines, title="PHEDEV DOCTOR", border_color="border",
                               title_color="gold", width=panel_w, icon=theme.glyph("spark"))
    rc = 0 if all(ok for _, ok, _, req in checks if req) else 1
    return panel_text, rc


def render_config(cfg: config.Config, key: str | None = None) -> str:
    values = dict(vars(cfg))
    values["api_key"] = "(set)" if cfg.api_key else "(not set)"
    if key:
        if key not in values:
            raise KeyError(key)
        return widgets.kv_grid([(key, theme.gold(str(values[key]) or "(default)", bold=True))],
                               title="CONFIG", icon=theme.glyph("gear"))
    rows = []
    for k, v in values.items():
        val_s = theme.muted("(auto / empty)") if v == "" else (
            theme.cyan(str(v)) if isinstance(v, int) else theme.gold(str(v)))
        rows.append([theme.fg(k, "text", bold=True), val_s])
    return widgets.table(["KEY", "VALUE"], rows, title="CONFIGURATION",
                         footer="change with: phedev config KEY VALUE  (or env PHEDEV_<KEY>)")


def render_apk_summary(report: dict) -> str:
    pkg = report.get("package") or "(unknown)"
    findings = report.get("findings", [])
    perms = report.get("permissions", [])
    classes = report.get("classes", {})
    sev_counts = {"high": 0, "medium": 0, "low": 0, "info": 0}
    for f in findings:
        sev = str(f.get("severity", "info")).lower()
        sev_counts[sev] = sev_counts.get(sev, 0) + 1
    summary_lines = [
        f"{theme.muted('Package:')} {theme.gold(pkg, bold=True)}   "
        f"{theme.muted('SDK:')} {theme.cyan(str(report.get('min_sdk', '?')))}"
        f"{theme.muted(' → ')}{theme.cyan(str(report.get('target_sdk', '?')))}",
        f"{theme.muted('SHA-256:')} {theme.fg(str(report.get('sha256', ''))[:32] + '...', 'soft')}",
        f"{theme.muted('Permissions:')} {theme.fg(str(len(perms)), 'text', bold=True)}   "
        f"{theme.muted('Classes:')} {theme.fg(str(len(classes)), 'text', bold=True)}   "
        f"{theme.muted('Findings:')} {theme.fg(str(len(findings)), 'text', bold=True)}",
        "",
        f"{widgets.badge('HIGH ' + str(sev_counts.get('high', 0)), 'coral', 'pill_err')}  "
        f"{widgets.badge('MED ' + str(sev_counts.get('medium', 0)), 'amber', 'pill_amb')}  "
        f"{widgets.badge('LOW ' + str(sev_counts.get('low', 0)), 'cyan', 'pill_cyan')}",
    ]
    out = [widgets.panel(summary_lines, title="APK SECURITY REPORT",
                         border_color="gold_lo", title_color="gold_hi", icon=theme.glyph("diamond"))]
    if findings:
        rows = []
        for f in findings[:25]:
            sev = str(f.get("severity", "info")).lower()
            sc, sbg = ("coral", "pill_err") if sev == "high" else (
                ("amber", "pill_amb") if sev == "medium" else ("cyan", "pill_cyan"))
            rows.append([widgets.badge(sev.upper(), sc, sbg), theme.fg(f.get("title", ""), "text"),
                         theme.muted(str(f.get("detail", ""))[:60])])
        out.append("")
        out.append(widgets.table(["SEV", "FINDING", "DETAIL"], rows, title=f"FINDINGS ({len(findings)})"))
    if report.get("errors"):
        out.append("")
        out.append(widgets.panel([theme.err(e) for e in report["errors"]],
                                 title="PARSER ERRORS", border_color="coral", title_color="coral"))
    return "\n".join(out)


def render_project_view(data: dict) -> str:
    root = data.get("root", ".")
    files = data.get("files", [])
    return "\n" + widgets.tree(f"{root} ({len(files)} files)", files, max_items=90) + "\n"
