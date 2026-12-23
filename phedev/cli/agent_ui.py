"""Live autonomous agent timeline renderer with tool badges, diffs, and interactive approval."""
from __future__ import annotations

import json
import sys
import time
from collections.abc import Callable

import httpx

from phedev.cli import theme, widgets
from phedev.cli.markdown import render_markdown

TOOL_META = {
    "inspect_workspace": ("INSP", "cyan", "pill_cyan"),
    "powershell": ("PS", "cyan", "pill_cyan"),
    "list_files":        ("LIST", "cyan", "pill_cyan"),
    "find_files":        ("GLOB", "cyan", "pill_cyan"),
    "find_symbols":      ("SYMB", "violet", "pill_vio"),
    "project_outline":   ("MAP ", "gold_hi", "pill_gold"),
    "analyze_code":      ("AST ", "violet", "pill_vio"),
    "import_graph":      ("DEPS", "blue", "pill_cyan"),
    "git_status":        ("GIT ", "cyan", "pill_cyan"),
    "calc":              ("CALC", "emerald", "pill_ok"),
    "improve_prompt":    ("PRMT", "gold_hi", "pill_gold"),
    "read_file":         ("READ", "blue", "pill_cyan"),
    "read_range":        ("READ", "blue", "pill_cyan"),
    "search":            ("FIND", "violet", "pill_vio"),
    "patch_file":        ("PTCH", "amber", "pill_amb"),
    "write_file":        ("EDIT", "amber", "pill_amb"),
    "run_tests":         ("TEST", "gold_hi", "pill_gold"),
    "final":             ("DONE", "emerald", "pill_ok"),
    "error":             ("ERR!", "coral", "pill_err"),
}


def _format_duration(ms: int | float) -> str:
    if ms < 1000:
        return f"{int(ms)}ms"
    return f"{ms / 1000:.1f}s"


def _summarize_args(tool: str, args: dict) -> str:
    if tool in ("read_file", "analyze_code", "import_graph"):
        return theme.cyan(str(args.get("path", "")))
    if tool == "read_range":
        return f"{theme.cyan(str(args.get('path', '')))} {theme.muted(str(args.get('start_line', 1)) + '-' + str(args.get('end_line', 200)))}"
    if tool in ("search", "find_files", "find_symbols"):
        q = args.get("query", "")
        return theme.violet(repr(str(q))) if q else theme.muted("(empty query)")
    if tool in ("write_file", "patch_file"):
        p = theme.gold(str(args.get("path", "")))
        c = args.get("content", "")
        return f"{p} {theme.muted(str(c))}" if c else p
    if tool == "run_tests":
        return theme.style(str(args.get("command", "")), fg="gold_hi", bold=True)
    if tool == "calc":
        return theme.gold(str(args.get("query", args.get("content", ""))))
    if tool == "improve_prompt":
        return theme.muted(f"mode={args.get('query', 'auto')}")
    if tool == "final":
        return theme.ok("preparing final response")
    if tool == "powershell":
        return theme.muted("Get-ChildItem -Recurse -File")
    if tool == "inspect_workspace":
        return theme.muted("inspecting workspace")
    if tool == "list_files":
        return theme.muted("scanning workspace")
    if tool == "project_outline":
        return theme.muted("mapping architecture")
    if tool == "git_status":
        return theme.muted("checking git status")
    return theme.muted(json.dumps(args, ensure_ascii=False)[:80]) if args else ""


def _obs_preview(tool: str, obs: str) -> list[str]:
    text = (obs or "").strip()
    if not text:
        return []
    lines = text.splitlines()
    if tool == "inspect_workspace":
        count_line = next((ln for ln in lines if ln.startswith("Files listed:")), "")
        root_line = next((ln for ln in lines if ln.startswith("Project root:")), "")
        out = [theme.muted(ln) for ln in (root_line, count_line) if ln]
        return out or [theme.muted(theme.truncate_ansi(lines[0], max(24, theme.term_width() - 12)))]
    if tool == "list_files":
        return [theme.muted(f"{len(lines)} file(s) listed")]
    if tool == "read_file":
        return [theme.muted(f"{len(lines)} line(s), {len(text)} chars read")]
    if tool == "search":
        preview = lines[:3]
        out = [theme.fg(theme.truncate_ansi(ln, max(24, theme.term_width() - 12)), "soft") for ln in preview]
        if len(lines) > 3:
            out.append(theme.muted(f"... +{len(lines) - 3} more hit(s)"))
        return out
    if tool == "write_file":
        return [theme.ok(text)] if "written" == text else [theme.warn(text)]
    if tool == "run_tests":
        out = []
        for ln in lines[:4]:
            c = "coral" if "FAIL" in ln or "ERROR" in ln else ("emerald" if "passed" in ln else "soft")
            out.append(theme.fg(theme.truncate_ansi(ln, max(24, theme.term_width() - 12)), c))
        if len(lines) > 4:
            out.append(theme.muted(f"... ({len(lines) - 4} more output line(s))"))
        return out
    if tool == "error":
        return [theme.err(theme.truncate_ansi(lines[0], max(24, theme.term_width() - 12)))]
    return [theme.muted(theme.truncate_ansi(lines[0], max(24, theme.term_width() - 12)))]


class AgentTimeline:
    """Renders real-time events from /api/agent/stream (or batch result from /api/agent/run)."""

    def __init__(self, stream=None):
        self.stream = stream if stream is not None else sys.stdout
        self.spinner: widgets.Spinner | None = None
        self.started = time.monotonic()
        self.current_step = 0
        self.current_args: dict = {}
        self.last_tool = ""

    def _stop_spinner(self) -> None:
        if self.spinner is not None:
            self.spinner.stop()
            self.spinner = None

    def _write(self, text: str = "") -> None:
        self.stream.write(text + "\n")
        self.stream.flush()

    def handle(self, event: dict) -> dict | None:
        etype = event.get("type", "")
        if etype == "start":
            self.started = time.monotonic()
            task = event.get("task", "")
            intent = event.get("intent", "chat")
            model = event.get("model", "auto")
            skills = event.get("skills", [])
            ws = event.get("workspace", ".")
            perms = [
                widgets.badge("WRITE ON", "amber", "pill_amb") if event.get("allow_write")
                else theme.fg("write:propose", "dim"),
                widgets.badge("EXEC ON", "coral", "pill_err") if event.get("allow_exec")
                else theme.fg("exec:off", "dim"),
            ]
            lines = [
                f"{theme.style(task, fg='text', bold=True)}",
                "",
                f"{theme.muted('Intent:')} {widgets.badge(intent.upper(), 'violet', 'pill_vio')}  "
                f"{theme.muted('Model:')} {theme.cyan(model, bold=True)}  "
                f"{'  '.join(perms)}",
                f"{theme.muted('Workspace:')} {theme.fg(ws, 'soft')}",
            ]
            if skills:
                pills = " ".join(widgets.badge(s, "gold_hi", "pill_gold", bold=False) for s in skills)
                lines.append(f"{theme.muted('Skills:')} {pills}")
            self._write("")
            self._write(widgets.panel(lines, title="AGENT RUN", subtitle=f"max {event.get('max_steps', 12)} steps",
                                      border_color="gold_lo", title_color="gold_hi",
                                      icon=theme.glyph("spark")))
            self._write("")

        elif etype == "plan":
            plan = event.get("plan") or {}
            psteps = plan.get("steps") or []
            if psteps:
                plines = [f"  {theme.cyan(str(i + 1) + '.')} {theme.fg(s, 'soft')}" for i, s in enumerate(psteps)]
                if plan.get("candidate_files"):
                    plines.append(f"{theme.muted('Targets:')} {theme.gold(', '.join(plan['candidate_files'][:4]))}")
                self._write(widgets.panel(plines, title="PRE-FLIGHT PLAN",
                                          border_color="border", title_color="cyan",
                                          icon=theme.glyph("diamond")))
                self._write("")

        elif etype == "lab":
            lab = event.get("lab") or {}
            analyzed = lab.get("analyzed") or []
            issues = lab.get("issues") or []
            if lab.get("file_count", 0) > 0:
                llines = [f"{theme.muted('Files:')} {theme.fg(', '.join((lab.get('files') or [])[:8]), 'soft')}"]
                for item in analyzed:
                    syms = ", ".join((item.get("classes") or []) + (item.get("functions") or [])[:4])
                    llines.append(f"  {theme.cyan(item['path'])} ({item['lines']}L)" + (f"  {theme.muted(syms)}" if syms else ""))
                for iss in issues[:4]:
                    llines.append(f"  {theme.warn('[' + iss['severity'].upper() + ']')} {iss['path']}:{iss['line']} {iss['message']}")
                self._write(widgets.panel(llines, title="AUTO-LAB ANALYSIS",
                                          border_color="border", title_color="gold",
                                          icon=theme.glyph("bolt")))
                self._write("")

        elif etype == "thinking":
            self._stop_spinner()
            step = event.get("step", 0)
            max_s = event.get("max_steps", 12)
            self.current_step = step
            self.spinner = widgets.Spinner(f"Step {step}/{max_s}  Thinking...", color="violet", stream=self.stream)
            self.spinner.start()

        elif etype == "action":
            self._stop_spinner()
            step = event.get("step", self.current_step)
            tool = event.get("tool", "")
            args = event.get("args", {})
            self.last_tool = tool
            self.current_args = args
            label, color, bg = TOOL_META.get(tool, (tool.upper()[:4], "soft", "surface"))
            node = theme.fg(theme.glyph("diamond"), color)
            step_lbl = theme.fg(f"{step:02d}", "dim")
            b = widgets.badge(label, color, bg)
            detail = _summarize_args(tool, args)
            self._write(f"  {step_lbl} {node} {b}  {detail}")
            if tool == "run_tests":
                self.spinner = widgets.Spinner(f"Running {args.get('command', 'tests')}...", color="gold",
                                               stream=self.stream)
                self.spinner.start()

        elif etype == "file_written":
            self._stop_spinner()
            diff = event.get("diff", "")
            path = event.get("path", "")
            if diff:
                self._write(theme.fg("     " + theme.glyph("v"), "dim"))
                for ln in widgets.diff_view(diff, title=f"written: {path}", max_lines=24,
                                            width=max(40, theme.term_width() - 8)).splitlines():
                    self._write("     " + ln)

        elif etype == "proposal":
            self._stop_spinner()
            prop = event.get("proposal", {})
            diff = prop.get("diff", "")
            path = prop.get("path", "")
            if diff:
                for ln in widgets.diff_view(diff, title=f"proposal: {path}", max_lines=24,
                                            width=max(40, theme.term_width() - 8)).splitlines():
                    self._write("     " + ln)

        elif etype == "verified":
            self._stop_spinner()
            ok = bool(event.get("verified"))
            code = event.get("exit_code", -1)
            cmd = event.get("command", "")
            tag = (widgets.badge(f"{theme.glyph('check')} PASS", "emerald", "pill_ok")
                   if ok else widgets.badge(f"{theme.glyph('cross')} EXIT {code}", "coral", "pill_err"))
            self._write(f"     {theme.fg(theme.glyph('v'), 'dim')}  {tag}  {theme.muted(cmd)}")

        elif etype == "observation":
            self._stop_spinner()
            tool = event.get("tool", self.last_tool)
            elapsed = _format_duration(event.get("elapsed_ms", 0))
            ok = event.get("ok", True)
            bar = theme.fg(theme.glyph("v"), "dim")
            if tool == "error" or not ok:
                step = event.get("step", self.current_step)
                b = widgets.badge("ERR!", "coral", "pill_err")
                self._write(f"  {theme.fg(f'{step:02d}', 'dim')} {theme.err(theme.glyph('cross'))} {b}  {theme.muted(elapsed)}")
            for ln in _obs_preview(tool, event.get("observation", "")):
                self._write(f"     {bar}  {ln}")
            if tool != "final":
                self._write(f"     {bar}  {theme.fg(elapsed, 'dim')}")

        elif etype == "error":
            self._stop_spinner()
            self._write(f"\n  {widgets.badge('ERROR', 'coral', 'pill_err')}  {theme.err(event.get('error', 'unknown error'))}\n")

        elif etype == "done":
            self._stop_spinner()
            result = event.get("result", {})
            self.render_summary(result)
            return result

        return None

    def render_summary(self, result: dict) -> None:
        status = result.get("status", "unknown")
        verified = bool(result.get("verified"))
        changed = result.get("changed_files", [])
        proposals = result.get("proposals", [])
        steps = result.get("steps", [])
        elapsed_ms = result.get("elapsed_ms", int((time.monotonic() - self.started) * 1000))

        status_style = {
            "finished": ("emerald", "pill_ok"),
            "awaiting_approval": ("amber", "pill_amb"),
            "step_limit": ("amber", "pill_amb"),
            "loop_stopped": ("amber", "pill_amb"),
            "failed": ("coral", "pill_err"),
        }.get(status, ("soft", "surface"))

        ver_badge = (widgets.badge(f"{theme.glyph('check')} VERIFIED", "emerald", "pill_ok")
                     if verified else theme.fg(f"{theme.glyph('bullet')} unverified", "muted"))

        self._write("")
        self._write(widgets.hr(
            f"{widgets.badge(status.upper().replace('_', ' '), status_style[0], status_style[1])}  "
            f"{ver_badge}  {theme.muted(f'{len(steps)} step(s) • {_format_duration(elapsed_ms)}')}",
            color="border",
        ))
        answer = (result.get("answer") or "").strip()
        if answer:
            self._write("")
            self._write(render_markdown(answer, indent="  "))
        if changed:
            files_str = ", ".join(theme.ok(f) for f in changed)
            self._write(f"\n  {theme.muted('Modified:')} {files_str}")
        if proposals:
            self._write(f"  {theme.warn(f'{len(proposals)} pending proposal(s) awaiting approval')}")
        self._write("")

    def render_batch(self, result: dict) -> None:
        """Fallback renderer when server only supports /api/agent/run."""
        self.handle({"type": "start", "task": "(agent run)", "intent": result.get("intent", "chat"),
                     "model": "server", "skills": result.get("skills", []), "workspace": ".",
                     "max_steps": len(result.get("steps", [])) or 12,
                     "allow_write": bool(result.get("changed_files")), "allow_exec": bool(result.get("verified"))})
        for step in result.get("steps", []):
            tool = step.get("tool", "")
            self.handle({"type": "action", "step": step.get("step", 0), "tool": tool, "args": {}})
            self.handle({"type": "observation", "step": step.get("step", 0), "tool": tool,
                         "ok": tool != "error", "elapsed_ms": 0, "observation": step.get("observation", "")})
        self.render_summary(result)


def review_proposals(result: dict,
                     approve_fn: Callable[[str], dict],
                     reject_fn: Callable[[str], dict] | None = None,
                     stream=None) -> int:
    """Interactive proposal review loop with full diff inspection and apply-all support."""
    proposals = result.get("proposals", [])
    if not proposals:
        return 0
    out = stream if stream is not None else sys.stdout
    interactive = sys.stdin.isatty()
    if not interactive:
        for prop in proposals:
            out.write(widgets.diff_view(prop.get("diff", ""), title=prop.get("path", "")) + "\n")
        return 0

    apply_all = False
    applied = 0
    for idx, prop in enumerate(proposals, 1):
        path = prop.get("path", "")
        diff = prop.get("diff", "")
        pid = prop.get("id", "")
        if not apply_all:
            out.write("\n" + widgets.diff_view(diff, title=f"[{idx}/{len(proposals)}] {path}", max_lines=40) + "\n")
        while True:
            if apply_all:
                choice = "y"
            else:
                hint = (f"  {theme.gold(theme.glyph('prompt'), bold=True)} "
                        f"Apply {theme.cyan(path, bold=True)}? "
                        f"{theme.fg('[y]', 'emerald', bold=True)}es  "
                        f"{theme.fg('[n]', 'coral', bold=True)}o  "
                        f"{theme.fg('[a]', 'gold', bold=True)}ll  "
                        f"{theme.fg('[d]', 'cyan', bold=True)}iff  "
                        f"{theme.muted('(default: n)')}: ")
                try:
                    choice = input(hint).strip().lower() or "n"
                except (EOFError, KeyboardInterrupt):
                    out.write("\n" + theme.muted("  Remaining proposals left pending.") + "\n")
                    return applied
            if choice in ("d", "diff"):
                out.write("\n" + widgets.diff_view(diff, title=f"FULL DIFF: {path}", max_lines=500) + "\n")
                continue
            if choice in ("a", "all"):
                apply_all = True
                choice = "y"
            if choice in ("y", "yes"):
                res = approve_fn(pid)
                bk = f"  {theme.muted('backup: ' + res['backup'])}" if res.get("backup") else ""
                out.write(f"  {theme.ok(theme.glyph('check') + ' Applied ' + path, bold=True)}{bk}\n")
                applied += 1
                break
            if choice in ("n", "no"):
                if reject_fn is not None:
                    try:
                        reject_fn(pid)
                    except Exception:
                        pass
                out.write(f"  {theme.muted(theme.glyph('cross') + ' Skipped ' + path)}\n")
                break
            out.write(f"  {theme.muted('Please enter y, n, a, or d.')}\n")
    return applied


def stream_agent_request(make_client: Callable[[], httpx.Client], payload: dict,
                         stream=None) -> dict | None:
    """Call /api/agent/stream with graceful fallback to /api/agent/run."""
    timeline = AgentTimeline(stream=stream)
    try:
        with make_client() as http, http.stream("POST", "/api/agent/stream", json=payload) as resp:
            if resp.status_code == 404:
                resp.read()
                fallback = http.post("/api/agent/run", json=payload)
                if fallback.status_code >= 400:
                    raise RuntimeError(f"HTTP {fallback.status_code}: {fallback.text[:600]}")
                result = fallback.json()
                timeline.render_batch(result)
                return result
            if resp.status_code != 200:
                resp.read()
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:600]}")
            final_result = None
            for line in resp.iter_lines():
                if not line.startswith("data: "):
                    continue
                raw = line[6:].strip()
                if raw == "[DONE]":
                    break
                event = json.loads(raw)
                res = timeline.handle(event)
                if res is not None:
                    final_result = res
            return final_result
    except KeyboardInterrupt:
        timeline._stop_spinner()
        out = stream if stream is not None else sys.stdout
        out.write(f"\n  {theme.warn('Agent interrupted by user.')}\n")
        return None
