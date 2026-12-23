"""Interactive PHEDEV AI Agents CLI Studio (REPL)."""
from __future__ import annotations

import difflib
import os
import shlex
import sys
import uuid
from dataclasses import dataclass, field
from pathlib import Path

import httpx

from phedev import __version__, config
from phedev.android_lab import inspector
from phedev.cli import agent_ui, theme, views, widgets
from phedev.cli.markdown import render_markdown
from phedev.engine import hardware
from phedev.engine.models import ModelError, ModelManager
from phedev.skills.router import SkillRegistry

COMMANDS: list[tuple[str, str, str, str]] = [
    # (cmd, group, usage, description)
    ("/help",      "Session", "/help",                 "Show this command reference"),
    ("/mode",      "Session", "/mode [agent|chat]",    "Switch between Agent & Chat mode"),
    ("/new",       "Session", "/new",                  "Start a fresh conversation session"),
    ("/clear",     "Session", "/clear",                "Clear terminal & redraw banner"),
    ("/exit",      "Session", "/exit",                 "Exit PHEDEV CLI (/quit)"),

    ("/agent",     "Agent",   "/agent <task>",         "Run autonomous agent on workspace"),
    ("/workspace", "Agent",   "/workspace [path]",     "View or change active workspace"),
    ("/files",     "Agent",   "/files [path]",         "Show colorized project file tree"),
    ("/write",     "Agent",   "/write [on|off]",       "Toggle direct file write permission"),
    ("/exec",      "Agent",   "/exec [on|off]",        "Toggle test execution permission"),

    ("/models",    "Models",  "/models",               "List installed GGUF models"),
    ("/use",       "Models",  "/use <model>",          "Select active/default model"),
    ("/load",      "Models",  "/load <model>",         "Load a model into the server"),
    ("/unload",    "Models",  "/unload",               "Unload the active model"),

    ("/skills",    "Tools",   "/skills [query]",       "List or route 170 built-in skills"),
    ("/skill",     "Tools",   "/skill <name>",         "Inspect a skill's instructions"),
    ("/prompt",    "Tools",   "/prompt <text>",        "Score & optimize a prompt instantly"),
    ("/evolve",    "Tools",   "/evolve <profile>",     "Self-improve a stored prompt profile"),
    ("/outline",   "Tools",   "/outline [path]",       "Compact project architecture map"),
    ("/analyze-code", "Tools", "/analyze-code <file>", "AST complexity & smell analysis"),
    ("/calc",      "Tools",   "/calc <expr>",          "Safe exact math/unit calculator"),
    ("/analyze",   "Tools",   "/analyze <apk> [--jadx]", "Static Android APK security audit"),
    ("/memory",    "Tools",   "/memory [query]",       "View or search SQLite memory"),
    ("/remember",  "Tools",   "/remember <note>",      "Save a note into project memory"),
    ("/history",   "Tools",   "/history",              "Show current session history"),

    ("/status",    "System",  "/status",               "Live server, RAM & GPU telemetry"),
    ("/doctor",    "System",  "/doctor",               "Run installation diagnostics"),
    ("/config",    "System",  "/config [key] [val]",   "View or update configuration"),
]

CMD_NAMES = [c[0] for c in COMMANDS] + ["/quit", "/?"]


@dataclass
class SessionState:
    session_id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])
    mode: str = "agent"
    workspace: str = "."
    allow_write: bool = False
    allow_exec: bool = False
    model: str = ""
    turns: int = 0
    agent_runs: int = 0
    server_online: bool = False
    active_model: str = ""
    skills_count: int = 0
    ram_free_gb: float = 0.0
    gpu: str = ""


def _read_prompt_toolkit(prompt_str: str, bottom_bar: str):
    """Optional prompt_toolkit input with slash autocomplete if user has it installed."""
    from prompt_toolkit import PromptSession
    from prompt_toolkit.completion import WordCompleter
    from prompt_toolkit.formatted_text import ANSI

    completer = WordCompleter(CMD_NAMES, ignore_case=True, sentence=True)
    ps = PromptSession(completer=completer)
    return ps.prompt(ANSI(prompt_str), bottom_toolbar=ANSI(bottom_bar))


def _read_input(prompt_str: str, bottom_bar: str) -> str:
    """UTF-8 & Vietnamese-IME safe input reader with optional prompt_toolkit support."""
    if sys.stdin.isatty() and os.environ.get("PHEDEV_USE_PTK", "1") != "0":
        try:
            import prompt_toolkit  # noqa: F401
            return _read_prompt_toolkit(prompt_str, bottom_bar)
        except Exception:
            pass
    print(f"  {bottom_bar}")
    first = input(prompt_str)
    # Multi-line continuation via trailing '\' or triple backticks ```
    if first.strip().startswith("```") and first.strip().count("```") == 1:
        lines = [first]
        cont = theme.fg("  ... ", "dim")
        while True:
            nxt = input(cont)
            lines.append(nxt)
            if nxt.strip().endswith("```"):
                break
        return "\n".join(lines)
    if first.endswith("\\"):
        lines = [first[:-1]]
        cont = theme.fg("  ... ", "dim")
        while True:
            nxt = input(cont)
            if nxt.endswith("\\"):
                lines.append(nxt[:-1])
            else:
                lines.append(nxt)
                break
        return "\n".join(lines)
    return first


def _render_help() -> str:
    groups: dict[str, list[tuple[str, str]]] = {}
    for _cmd, grp, usage, desc in COMMANDS:
        groups.setdefault(grp, []).append((usage, desc))
    lines: list[str] = []
    for grp, items in groups.items():
        if lines:
            lines.append("")
        lines.append(theme.style(f"▸ {grp}", fg="cyan", bold=True))
        for usage, desc in items:
            lines.append(f"  {theme.pad_ansi(theme.gold(usage, bold=True), 26)}  {theme.fg(desc, 'soft')}")
    lines.append("")
    lines.append(theme.muted("Tips: end line with \\ for multi-line  •  wrap blocks with ```  •  Ctrl+C stops turn"))
    return widgets.panel(lines, title="PHEDEV COMMANDS", subtitle="slash reference",
                         border_color="border", title_color="gold", icon=theme.glyph("spark"))


def _toggle(arg: str, current: bool) -> bool:
    a = arg.strip().lower()
    if a in ("on", "true", "1", "yes"):
        return True
    if a in ("off", "false", "0", "no"):
        return False
    return not current


def _status_line(state: SessionState, cfg: config.Config) -> str:
    mode_tag = (theme.style(f"{theme.glyph('spark')} AGENT", fg="gold_hi", bold=True)
                if state.mode == "agent"
                else theme.style(f"{theme.glyph('spark')} CHAT", fg="cyan", bold=True))
    model_lbl = theme.truncate_ansi(state.model or state.active_model or cfg.default_model or "auto", 24)
    write_tag = theme.warn("write:ON", bold=True) if state.allow_write else theme.fg("write:ask", "dim")
    exec_tag = theme.err("exec:ON", bold=True) if state.allow_exec else theme.fg("exec:off", "dim")
    srv_tag = (theme.ok(theme.glyph("dot")) if state.server_online else theme.err(theme.glyph("dot")))
    return widgets.status_bar([
        f"{srv_tag} {mode_tag}",
        theme.fg(model_lbl, "soft"),
        theme.cyan(theme.truncate_ansi(state.workspace, 20)),
        f"{write_tag} {exec_tag}",
        theme.muted(f"#{state.session_id[:6]} ({state.turns})"),
    ])


def _refresh_state(state: SessionState, cfg: config.Config, call_fn) -> None:
    try:
        mon = call_fn(cfg, "GET", "/api/monitor")
        state.server_online = True
        eng = mon.get("engine") or {}
        state.active_model = str(eng.get("model") or eng.get("name") or "")
        state.ram_free_gb = mon.get("ram_free", 0) / (1024 ** 3)
        state.gpu = str(mon.get("gpu") or "")
    except Exception:
        state.server_online = False
        _tot, free = hardware.total_and_free_ram()
        state.ram_free_gb = free / (1024 ** 3)
        state.gpu = hardware.gpu_name()
    try:
        reg = SkillRegistry(Path(__file__).resolve().parents[1] / "skills" / "library")
        state.skills_count = len(reg.skills)
    except Exception:
        state.skills_count = 0


def _draw_banner(state: SessionState, cfg: config.Config, compact: bool = False) -> None:
    print(widgets.banner(
        version=__version__,
        server_online=state.server_online,
        model=state.model or state.active_model or cfg.default_model or "auto-route",
        skills_count=state.skills_count,
        mode=state.mode,
        workspace=state.workspace,
        allow_write=state.allow_write,
        allow_exec=state.allow_exec,
        ram_free_gb=state.ram_free_gb,
        gpu=state.gpu,
        compact=compact,
    ))
    if not state.server_online:
        print(f"  {theme.warn(theme.glyph('warn'))} Server offline. Start it with "
              f"{theme.gold('phedev server --background', bold=True)}  "
              f"{theme.muted('(local commands still work: /models /skills /doctor /analyze)')}")
    print(f"  {theme.muted('Type a task or message,')} {theme.gold('/help')} "
          f"{theme.muted('for commands,')} {theme.gold('/mode chat')} "
          f"{theme.muted('to toggle mode,')} {theme.gold('/exit')} {theme.muted('to quit.')}\n")


def run_repl(cfg: config.Config, make_client, call_fn, initial_mode: str = "agent",
             initial_workspace: str = ".", initial_model: str = "") -> int:
    state = SessionState(
        mode=initial_mode if initial_mode in ("agent", "chat") else "agent",
        workspace=str(Path(initial_workspace).expanduser().resolve()),
        model=initial_model or cfg.default_model,
    )
    _refresh_state(state, cfg, call_fn)
    _draw_banner(state, cfg)

    ctrl_c_count = 0
    while True:
        try:
            prompt_glyph = theme.glyph("prompt")
            p_color = "gold_hi" if state.mode == "agent" else "cyan"
            prompt_str = f"  {theme.fg(prompt_glyph, p_color, bold=True)} "
            raw = _read_input(prompt_str, _status_line(state, cfg))
            ctrl_c_count = 0
        except EOFError:
            print()
            break
        except KeyboardInterrupt:
            ctrl_c_count += 1
            print()
            if ctrl_c_count >= 2:
                break
            print(f"  {theme.muted('Press Ctrl+C again or type /exit to quit.')}")
            continue

        text = raw.strip()
        if not text:
            continue

        # ── Slash commands ───────────────────────────────────────────────
        if text.startswith("/"):
            parts = text.split(maxsplit=1)
            cmd = parts[0].lower()
            arg = parts[1].strip() if len(parts) > 1 else ""

            if cmd in ("/exit", "/quit"):
                break
            if cmd in ("/help", "/?"):
                print("\n" + _render_help() + "\n")
                continue
            if cmd == "/clear":
                sys.stdout.write("\x1b[2J\x1b[H")
                sys.stdout.flush()
                _refresh_state(state, cfg, call_fn)
                _draw_banner(state, cfg, compact=True)
                continue
            if cmd == "/new":
                state.session_id = uuid.uuid4().hex[:12]
                state.turns = 0
                print(f"  {theme.ok(theme.glyph('check'))} New session: {theme.gold(state.session_id)}\n")
                continue
            if cmd == "/mode":
                if arg.lower() in ("agent", "chat"):
                    state.mode = arg.lower()
                elif not arg:
                    state.mode = "chat" if state.mode == "agent" else "agent"
                else:
                    print(f"  {theme.err('Usage: /mode [agent|chat]')}\n")
                    continue
                col = "gold_hi" if state.mode == "agent" else "cyan"
                print(f"  {theme.ok(theme.glyph('check'))} Mode switched to "
                      f"{widgets.badge(state.mode.upper(), col, 'pill_gold' if state.mode == 'agent' else 'pill_cyan')}\n")
                continue
            if cmd == "/workspace":
                if arg:
                    new_dir = Path(arg).expanduser()
                    if not new_dir.is_absolute():
                        new_dir = Path(state.workspace) / new_dir
                    if not new_dir.is_dir():
                        print(f"  {theme.err(f'Not a directory: {new_dir}')}\n")
                        continue
                    state.workspace = str(new_dir.resolve())
                    print(f"  {theme.ok(theme.glyph('check'))} Workspace set to {theme.cyan(state.workspace)}\n")
                else:
                    print(f"  {theme.muted('Active workspace:')} {theme.cyan(state.workspace)}\n")
                continue
            if cmd == "/write":
                state.allow_write = _toggle(arg, state.allow_write)
                st = theme.warn("ON (agent writes directly with backup)", bold=True) if state.allow_write else theme.muted("OFF (agent proposes diffs for approval)")
                print(f"  {theme.glyph('gear')} allow_write: {st}\n")
                continue
            if cmd == "/exec":
                state.allow_exec = _toggle(arg, state.allow_exec)
                if state.allow_exec:
                    print(f"  {theme.warn(theme.glyph('warn'))} allow_exec: {theme.err('ON', bold=True)} "
                          f"{theme.muted('(agent can run allow-listed test commands — no OS sandbox)')}\n")
                else:
                    print(f"  {theme.glyph('gear')} allow_exec: {theme.muted('OFF')}\n")
                continue
            if cmd == "/models":
                print("\n" + views.render_models(config.home() / "models", cfg.default_model, state.active_model) + "\n")
                continue
            if cmd == "/use":
                if not arg:
                    print(f"  {theme.err('Usage: /use <model>')}\n")
                    continue
                try:
                    m = ModelManager(config.home() / "models").get(arg)
                    config.save("default_model", m.name)
                    cfg.default_model = m.name
                    state.model = m.name
                    print(f"  {theme.ok(theme.glyph('check'))} Default model: {theme.gold(m.name, bold=True)}\n")
                except ModelError as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/load":
                if not arg:
                    print(f"  {theme.err('Usage: /load <model>')}\n")
                    continue
                try:
                    with widgets.Spinner(f"Loading {arg}...", color="gold") as sp:
                        info = call_fn(cfg, "POST", "/api/load", json={"model": arg})
                        sp.stop()
                    state.active_model = str(info.get("model") or info.get("name") or arg)
                    state.model = state.active_model
                    state.server_online = True
                    print(f"  {theme.ok(theme.glyph('check'))} Loaded {theme.gold(state.active_model, bold=True)}\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/unload":
                try:
                    call_fn(cfg, "POST", "/api/unload")
                    state.active_model = ""
                    print(f"  {theme.ok(theme.glyph('check'))} Model unloaded.\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/skills":
                print("\n" + views.render_skills(arg or None, limit=12) + "\n")
                continue
            if cmd == "/skill":
                if not arg:
                    print(f"  {theme.err('Usage: /skill <name>')}\n")
                    continue
                print("\n" + views.render_skill_detail(arg) + "\n")
                continue
            if cmd == "/prompt":
                if not arg:
                    print(f"  {theme.err('Usage: /prompt <text>')}\n")
                    continue
                from phedev.agent.brain import detect_intent
                from phedev.prompts import optimize_prompt
                opt = optimize_prompt(arg, intent=detect_intent(arg), mode="auto", use_llm=False)
                score_lbl = f"SCORE {opt['before']['score']} → {opt['after']['score']}"
                print(f"\n  {widgets.badge(score_lbl, 'gold_hi', 'pill_gold')}  "
                      f"{theme.ok('+' + str(opt['delta']))}  {theme.muted('mode=' + opt['mode'])}\n")
                print(opt["optimized"] + "\n")
                continue
            if cmd == "/evolve":
                target = arg or "agent:code"
                try:
                    data = call_fn(cfg, "POST", "/api/prompts/evolve", json={"profile": target, "rounds": 3})
                    print(f"\n  {widgets.badge('EVOLVED', 'emerald', 'pill_ok')} {theme.gold(target)}  "
                          f"{data['baseline_score']} → {data['final_score']} (+{data['delta']})\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/outline":
                from phedev.tools import smart_tools
                from phedev.tools.workspace import ProjectTools
                try:
                    ws = ProjectTools(str(Path(state.workspace) / Path(arg or ".").expanduser()), config.home() / "data" / "backups")
                    print("\n" + smart_tools.format_outline_text(smart_tools.project_outline(ws)) + "\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/analyze-code":
                if not arg:
                    print(f"  {theme.err('Usage: /analyze-code <file>')}\n")
                    continue
                from phedev.tools import smart_tools
                from phedev.tools.workspace import ProjectTools
                try:
                    ws = ProjectTools(state.workspace, config.home() / "data" / "backups", read_anywhere=True)
                    info = smart_tools.analyze_code(ws, arg)
                    print(f"\n  {theme.cyan(info['summary'])}")
                    for iss in info["issues"][:15]:
                        print(f"  [{iss['severity'].upper()}] L{iss['line']}: {iss['message']}")
                    print()
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/calc":
                if not arg:
                    print(f"  {theme.err('Usage: /calc <expression>')}\n")
                    continue
                from phedev.tools import smart_tools
                try:
                    res = smart_tools.safe_calc(arg)
                    print(f"  {theme.gold(res['expression'])} = {theme.ok(str(res['result']), bold=True)}\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/files":
                target = str((Path(state.workspace) / Path(arg or ".").expanduser()).resolve())
                try:
                    data = call_fn(cfg, "GET", "/api/project", params={"path": target})
                    print(views.render_project_view(data))
                except Exception as exc:
                    # Offline local fallback if directory exists
                    local = Path(target)
                    if local.is_dir():
                        files = [p.relative_to(local).as_posix() for p in sorted(local.rglob("*"))
                                 if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts][:120]
                        print("\n" + widgets.tree(f"{local.resolve()} ({len(files)} files)", files) + "\n")
                    else:
                        print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/status":
                try:
                    data = call_fn(cfg, "GET", "/api/monitor")
                    state.server_online = True
                    print("\n" + views.render_status(data) + "\n")
                except Exception as exc:
                    state.server_online = False
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/doctor":
                _refresh_state(state, cfg, call_fn)
                text_out, _ = views.render_doctor(cfg, state.server_online)
                print("\n" + text_out + "\n")
                continue
            if cmd == "/config":
                toks = arg.split(maxsplit=1) if arg else []
                try:
                    if len(toks) == 2:
                        config.save(toks[0], toks[1])
                        cfg = config.load()
                        print(f"  {theme.ok(theme.glyph('check'))} Saved {theme.gold(toks[0])} = {theme.cyan(toks[1])} "
                              f"{theme.muted('(restart server to apply)')}\n")
                    else:
                        print("\n" + views.render_config(cfg, toks[0] if toks else None) + "\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/analyze":
                if not arg:
                    print(f"  {theme.err('Usage: /analyze <path/to/app.apk> [--jadx]')}\n")
                    continue
                try:
                    toks = shlex.split(arg, posix=(sys.platform != "win32"))
                    use_jadx = "--jadx" in toks
                    apk_path = next(t for t in toks if not t.startswith("-")).strip('"')
                    with widgets.Spinner(f"Inspecting {apk_path}...", color="cyan"):
                        report = inspector.inspect(apk_path)
                        if use_jadx:
                            out_dir = config.home() / "data" / "decompiled" / report["sha256"][:16]
                            jres = inspector.decompile(apk_path, out_dir, cfg.jadx)
                            if jres.get("sources"):
                                report["findings"] += inspector.analyze_sources(out_dir)
                    print("\n" + views.render_apk_summary(report) + "\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/remember":
                if not arg:
                    print(f"  {theme.err('Usage: /remember <note>')}\n")
                    continue
                try:
                    call_fn(cfg, "POST", "/api/memory",
                            json={"kind": "project", "content": arg, "project": state.workspace})
                    print(f"  {theme.ok(theme.glyph('check'))} Saved to memory.\n")
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/memory":
                try:
                    params = {"q": arg} if arg else {}
                    data = call_fn(cfg, "GET", "/api/memory", params=params)
                    if arg:
                        res = data.get("results", [])
                        if not res:
                            print(f"  {theme.muted('No memory matches.')}\n")
                        else:
                            rows = [[theme.violet(r["source"]), theme.fg(r["content"][:90], "soft")] for r in res]
                            print("\n" + widgets.table(["SOURCE", "CONTENT"], rows, title=f"MEMORY SEARCH: {arg}") + "\n")
                    else:
                        notes = data.get("notes", [])[:15]
                        sessions = data.get("sessions", [])[:10]
                        if notes:
                            rows = [[theme.fg(str(n["id"]), "dim"), theme.cyan(n["kind"]),
                                     theme.fg(n["content"][:75], "soft")] for n in notes]
                            print("\n" + widgets.table(["ID", "KIND", "NOTE"], rows, title="NOTES"))
                        if sessions:
                            srows = [[theme.gold(s["session"]), theme.fg(str(s["messages"]), "soft")] for s in sessions]
                            print("\n" + widgets.table(["SESSION", "MSGS"], srows, title="RECENT SESSIONS"))
                        if not notes and not sessions:
                            print(f"  {theme.muted('Memory is empty. Use /remember <note>.')}")
                        print()
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/history":
                try:
                    hist = call_fn(cfg, "GET", "/api/memory", params={"session": state.session_id}).get("history", [])
                    if not hist:
                        print(f"  {theme.muted('No messages in this session yet.')}\n")
                    else:
                        print()
                        for msg in hist[-20:]:
                            role = msg.get("role", "?")
                            tag = widgets.badge("YOU", "cyan", "pill_cyan") if role == "user" else widgets.badge("AI", "gold_hi", "pill_gold")
                            snippet = theme.truncate_ansi(msg.get("content", "").replace("\n", " "), max(30, theme.term_width() - 14))
                            print(f"  {tag}  {theme.fg(snippet, 'soft')}")
                        print()
                except Exception as exc:
                    print(f"  {theme.err(str(exc))}\n")
                continue
            if cmd == "/agent":
                if not arg:
                    print(f"  {theme.err('Usage: /agent <task>')}\n")
                    continue
                _run_agent_turn(state, cfg, arg, make_client, call_fn)
                continue

            close = difflib.get_close_matches(cmd, CMD_NAMES, n=3, cutoff=0.45)
            hint = f"  Did you mean: {', '.join(theme.gold(c) for c in close)}?" if close else "  Type /help for commands."
            print(f"  {theme.err(f'Unknown command: {cmd}')}{hint}\n")
            continue

        # ── Natural prompt: route by active mode ─────────────────────────
        if state.mode == "agent":
            _run_agent_turn(state, cfg, text, make_client, call_fn)
        else:
            try:
                views.stream_chat(lambda: make_client(cfg), state.session_id, text, model=state.model or None)
                state.turns += 1
                state.server_online = True
            except Exception as exc:
                print(f"  {theme.err(str(exc))}\n")

    print(f"  {theme.fg(theme.glyph('spark'), 'gold')} "
          f"{theme.muted(f'Session #{state.session_id[:6]} ended  •  {state.turns} chat turn(s)  •  {state.agent_runs} agent run(s)')}\n")
    return 0


def _run_agent_turn(state: SessionState, cfg: config.Config, task: str, make_client, call_fn) -> None:
    payload = {
        "task": task,
        "workspace": state.workspace,
        "allow_write": state.allow_write,
        "allow_exec": state.allow_exec,
    }
    if state.model:
        payload["model"] = state.model
    try:
        result = agent_ui.stream_agent_request(lambda: make_client(cfg), payload)
        state.agent_runs += 1
        state.server_online = True
        if result and result.get("proposals"):
            agent_ui.review_proposals(
                result,
                approve_fn=lambda pid: call_fn(cfg, "POST", "/api/agent/approve", json={"id": pid}),
                reject_fn=lambda pid: call_fn(cfg, "POST", "/api/agent/reject", json={"id": pid}),
            )
    except httpx.ConnectError:
        state.server_online = False
        print(f"  {theme.err('Server is not running. Start it with: phedev server --background')}\n")
    except Exception as exc:
        print(f"  {theme.err(str(exc))}\n")
