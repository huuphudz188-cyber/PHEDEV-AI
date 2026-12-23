
"""phedev command line — PHEDEV AI VIP 3.0 Agents CLI Studio."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
import uuid
from pathlib import Path

import httpx

from phedev import __version__, config
from phedev.android_lab import inspector
from phedev.cli import agent_ui, repl, theme, views, widgets
from phedev.engine.models import ModelError, ModelManager
from phedev.memory.store import Memory
from phedev.prompts import (
    PromptEvolver,
    analyze_prompt,
    list_blueprints,
    optimize_prompt,
)
from phedev.tools import smart_tools
from phedev.tools.workspace import ProjectTools, ToolError


class CliError(Exception):
    pass


def client(cfg: config.Config) -> httpx.Client:
    host = "127.0.0.1" if cfg.host in ("0.0.0.0", "::") else cfg.host
    host = f"[{host}]" if ":" in host else host
    headers = {"x-api-key": cfg.api_key} if cfg.api_key else {}

    return httpx.Client(
        base_url=f"http://{host}:{cfg.port}",
        headers=headers,
        trust_env=False,
        timeout=cfg.request_timeout * max(1, cfg.max_agent_steps),
    )


def call(cfg, method: str, path: str, **kwargs) -> dict:
    try:
        with client(cfg) as http:
            response = http.request(method, path, **kwargs)
    except httpx.ConnectError as exc:
        raise CliError(
            "Server is not running. Start it with: phedev server --background"
        ) from exc

    if response.status_code >= 400:
        raise CliError(f"HTTP {response.status_code}: {response.text[:600]}")

    return response.json()


def alive(cfg) -> bool:
    try:
        call(cfg, "GET", "/health")
        return True
    except (CliError, httpx.HTTPError):
        return False


def show(value) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def serve(cfg, background: bool) -> int:
    if cfg.host not in ("127.0.0.1", "localhost", "::1") and len(cfg.api_key) < 16:
        raise CliError(
            "Refusing to listen beyond localhost without an api_key of 16+ characters"
        )

    if alive(cfg):
        raise CliError("A server is already running on this port")

    url = f"http://{cfg.host}:{cfg.port}"

    if background:
        log = config.home() / "data" / "server.log"
        log.parent.mkdir(parents=True, exist_ok=True)

        flags = (
            {"creationflags": 0x00000008 | 0x00000200}
            if sys.platform == "win32"
            else {"start_new_session": True}
        )

        with log.open("ab") as out:
            subprocess.Popen(
                [sys.executable, "-m", "phedev", "server"],
                stdout=out,
                stderr=out,
                stdin=subprocess.DEVNULL,
                cwd=config.home(),
                **flags,
            )

        with widgets.Spinner(
            f"Starting PHEDEV server on {url}...",
            color="gold",
        ) as sp:
            for _ in range(100):
                time.sleep(0.2)

                if alive(cfg):
                    sp.stop()
                    print(
                        widgets.panel(
                            [
                                f"{widgets.badge(theme.glyph('dot') + ' ONLINE', 'emerald', 'pill_ok')}  "
                                f"{theme.cyan(url, bold=True)}",
                                f"{theme.muted('Log:')} {theme.fg(str(log), 'soft')}",
                                f"{theme.muted('Launch CLI:')} {theme.gold('phedev', bold=True)}   "
                                f"{theme.muted('Stop:')} {theme.gold('phedev stop')}",
                            ],
                            title="PHEDEV SERVER STARTED",
                            border_color="emerald",
                            title_color="gold_hi",
                            icon=theme.glyph("spark"),
                        )
                    )
                    return 0

        raise CliError(f"Server did not start; see {log}")

    print(
        widgets.panel(
            [
                f"{widgets.badge('STARTING', 'gold_hi', 'pill_gold')}  "
                f"{theme.cyan(url, bold=True)}  {theme.muted(f'v{__version__}')}",
                f"{theme.muted('Web UI:')} {theme.fg(url, 'soft')}   "
                f"{theme.muted('Press Ctrl+C to stop.')}",
            ],
            title="PHEDEV AI SERVER",
            border_color="gold_lo",
            title_color="gold_hi",
            icon=theme.glyph("spark"),
        )
    )

    import uvicorn
    from phedev.server.app import create_app

    app = create_app(cfg)
    server = uvicorn.Server(
        uvicorn.Config(app, host=cfg.host, port=cfg.port)
    )
    app.state.server = server
    server.run()

    return 0


def ask(
    cfg,
    session: str,
    text: str,
    model: str | None = None,
) -> None:
    try:
        views.stream_chat(
            lambda: client(cfg),
            session,
            text,
            model=model,
        )
    except httpx.ConnectError as exc:
        raise CliError(
            "Server is not running. Start it with: phedev server --background"
        ) from exc
    except RuntimeError as exc:
        raise CliError(str(exc)) from exc


def run_agent_cli(
    cfg,
    task: str,
    workspace: str = ".",
    allow_write: bool = False,
    allow_exec: bool = False,
    model: str | None = None,
    as_json: bool = False,
) -> int:
    payload: dict = {
        "task": task,
        "workspace": str(Path(workspace).expanduser().resolve()),
        "allow_write": allow_write,
        "allow_exec": allow_exec,
    }

    if model:
        payload["model"] = model

    if as_json:
        result = call(cfg, "POST", "/api/agent/run", json=payload)
        show(result)
        return 0

    try:
        result = agent_ui.stream_agent_request(
            lambda: client(cfg),
            payload,
        )
    except httpx.ConnectError as exc:
        raise CliError(
            "Server is not running. Start it with: phedev server --background"
        ) from exc
    except RuntimeError as exc:
        raise CliError(str(exc)) from exc

    if result and result.get("proposals"):
        agent_ui.review_proposals(
            result,
            approve_fn=lambda pid: call(
                cfg,
                "POST",
                "/api/agent/approve",
                json={"id": pid},
            ),
            reject_fn=lambda pid: call(
                cfg,
                "POST",
                "/api/agent/reject",
                json={"id": pid},
            ),
        )

    return 0


def pull_with_progress(
    models: ModelManager,
    source: str,
    category: str,
    yes: bool,
) -> int:
    with widgets.Spinner("Inspecting model metadata...", color="cyan"):
        result = models.pull(
            source,
            category,
            confirm=False,
        )

    if result["status"] == "confirmation_required":
        size_s = (
            f"{result['size'] / 2**20:.1f} MB"
            if result["size"]
            else "unknown size"
        )

        print(
            widgets.panel(
                [
                    f"{theme.muted('Source:')} {theme.cyan(result['url'])}",
                    f"{theme.muted('Target:')} {theme.fg(result['target'], 'soft')}",
                    f"{theme.muted('Size:')}   {theme.gold(size_s, bold=True)}",
                ],
                title="DOWNLOAD MODEL",
                border_color="gold_lo",
                title_color="gold_hi",
                icon=theme.glyph("bolt"),
            )
        )

        if not yes:
            ans = input(
                f"  {theme.gold(theme.glyph('prompt'), bold=True)} Download? [y/N]: "
            ).strip().lower()

            if ans != "y":
                print(f"  {theme.muted('Cancelled.')}")
                return 1

    started = time.monotonic()
    last_draw = [0.0]
    interactive = theme.color_enabled() and sys.stdout.isatty()

    def on_progress(done: int, total: int) -> None:
        now = time.monotonic()

        if not interactive or (
            now - last_draw[0] < 0.08 and done != total
        ):
            return

        last_draw[0] = now
        bar = widgets.progress_bar(
            done,
            total,
            now - started,
            width=26,
        )

        sys.stdout.write(f"\r{bar}   ")
        sys.stdout.flush()

    result = models.pull(
        source,
        category,
        confirm=True,
        on_progress=on_progress,
    )

    if interactive:
        sys.stdout.write("\n")

    print(
        f"  {theme.ok(theme.glyph('check') + ' Downloaded:', bold=True)} "
        f"{theme.cyan(result['path'])} "
        f"({result['size'] / 2**20:.1f} MB)"
    )

    return 0


def doctor(cfg) -> int:
    output, rc = views.render_doctor(cfg, alive(cfg))
    print(output)
    return rc


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="phedev",
        description="PHEDEV AI VIP 3.0 — Autonomous Local AI Agents CLI Studio",
    )

    p.add_argument(
        "--no-color",
        action="store_true",
        help="disable ANSI colors",
    )
    p.add_argument(
        "--color",
        action="store_true",
        help="force ANSI colors on",
    )
    p.add_argument(
        "--mode",
        choices=("agent", "chat"),
        default="agent",
        help="initial REPL mode (default: agent)",
    )
    p.add_argument(
        "-w",
        "--workspace",
        default=".",
        help="initial project directory for interactive mode",
    )

    sub = p.add_subparsers(dest="command")

    s = sub.add_parser(
        "agent",
        help="run the autonomous AI agent with live step UI",
    )
    s.add_argument("task")
    s.add_argument("-p", "--path", default=".")
    s.add_argument("--write", action="store_true")
    s.add_argument("--exec", action="store_true")
    s.add_argument("--model")
    s.add_argument("--json", action="store_true")

    s = sub.add_parser(
        "chat",
        help="one-shot streaming chat or open chat REPL",
    )
    s.add_argument("prompt", nargs="?")
    s.add_argument("--session")
    s.add_argument("--model")

    s = sub.add_parser("server", help="run the API server")
    s.add_argument("--background", action="store_true")

    sub.add_parser("stop", help="stop the server")

    s = sub.add_parser("status", help="server telemetry dashboard")
    s.add_argument("--json", action="store_true")

    s = sub.add_parser("models", help="list GGUF models")
    s.add_argument("--json", action="store_true")

    sub.add_parser("doctor", help="check the installation")

    s = sub.add_parser("pull", help="download a GGUF model")
    s.add_argument("source")
    s.add_argument("--category", default="general")
    s.add_argument("--yes", action="store_true")

    s = sub.add_parser("use", help="set the default model")
    s.add_argument("model")

    s = sub.add_parser("skills", help="list or route skills")
    s.add_argument("query", nargs="?")
    s.add_argument("--inspect", metavar="NAME")

    s = sub.add_parser("analyze", help="static APK analysis")
    s.add_argument("apk")
    s.add_argument("-o", "--output")
    s.add_argument("--jadx", action="store_true")
    s.add_argument("--find")
    s.add_argument("--smali")

    s = sub.add_parser(
        "project",
        help="list a project tree or run the agent on it",
    )
    s.add_argument("path", nargs="?", default=".")
    s.add_argument("--task")
    s.add_argument("--write", action="store_true")
    s.add_argument("--exec", action="store_true")
    s.add_argument("--model")
    s.add_argument("--json", action="store_true")

    s = sub.add_parser("config", help="show or set configuration")
    s.add_argument("key", nargs="?")
    s.add_argument("value", nargs="?")

    s = sub.add_parser(
        "prompt",
        help="smart prompt analyzer, optimizer & self-evolution",
    )
    psub = s.add_subparsers(dest="prompt_cmd")

    pa = psub.add_parser("analyze")
    pa.add_argument("text")
    pa.add_argument("--json", action="store_true")

    po = psub.add_parser("optimize")
    po.add_argument("text")
    po.add_argument(
        "--mode",
        default="auto",
        choices=("auto", "structured", "concise", "reasoning", "agent"),
    )
    po.add_argument("--intent", default="")
    po.add_argument("--llm", action="store_true")
    po.add_argument("--save", metavar="PROFILE")
    po.add_argument("--json", action="store_true")

    pe = psub.add_parser("evolve")
    pe.add_argument("profile")
    pe.add_argument("--prompt", default="")
    pe.add_argument("--intent", default="code")
    pe.add_argument("--rounds", type=int, default=3)
    pe.add_argument("--llm", action="store_true")
    pe.add_argument("--no-promote", action="store_true")
    pe.add_argument("--json", action="store_true")

    psub.add_parser("list")

    ph = psub.add_parser("history")
    ph.add_argument("profile")

    pr = psub.add_parser("rollback")
    pr.add_argument("profile")
    pr.add_argument("version", type=int)

    s = sub.add_parser("tools", help="run smart engineering tools")
    tsub = s.add_subparsers(dest="tool_cmd")

    to = tsub.add_parser("outline")
    to.add_argument("path", nargs="?", default=".")
    to.add_argument("--json", action="store_true")

    ta = tsub.add_parser("analyze")
    ta.add_argument("file")
    ta.add_argument("--root", default=".")
    ta.add_argument("--json", action="store_true")

    ti = tsub.add_parser("imports")
    ti.add_argument("file")
    ti.add_argument("--root", default=".")

    tg = tsub.add_parser("git")
    tg.add_argument("path", nargs="?", default=".")

    tc = tsub.add_parser("calc")
    tc.add_argument("expression")

    return p


def run(args, cfg) -> int:
    if args.no_color:
        theme.set_color_mode(False)
    elif args.color:
        theme.set_color_mode(True)

    models = ModelManager(config.home() / "models")
    command = args.command

    if command is None:
        return repl.run_repl(
            cfg,
            client,
            call,
            initial_mode=args.mode,
            initial_workspace=args.workspace,
        )

    if command == "agent":
        return run_agent_cli(
            cfg,
            args.task,
            args.path,
            args.write,
            args.exec,
            args.model,
            as_json=args.json,
        )

    if command == "chat":
        if args.prompt:
            ask(
                cfg,
                args.session or uuid.uuid4().hex[:12],
                args.prompt,
                model=args.model,
            )
            return 0

        return repl.run_repl(
            cfg,
            client,
            call,
            initial_mode="chat",
            initial_workspace=args.workspace,
            initial_model=args.model or "",
        )

    if command == "server":
        return serve(cfg, args.background)

    elif command == "stop":
        res = call(cfg, "POST", "/api/shutdown")
        print(
            f"  {theme.ok(theme.glyph('check'))} Server status: "
            f"{theme.gold(str(res.get('status', 'stopping')))}"
        )

    elif command == "status":
        data = call(cfg, "GET", "/api/monitor")

        if args.json:
            show(data)
        else:
            print(views.render_status(data))

    elif command == "models":
        if args.json:
            show([m.dict() for m in models.list()])
        else:
            active = ""

            try:
                mon = call(cfg, "GET", "/api/monitor")
                active = str(
                    (mon.get("engine") or {}).get("model") or ""
                )
            except Exception:
                pass

            print(
                views.render_models(
                    config.home() / "models",
                    cfg.default_model,
                    active,
                )
            )

    elif command == "pull":
        return pull_with_progress(
            models,
            args.source,
            args.category,
            args.yes,
        )

    elif command == "use":
        selected = models.get(args.model).name
        config.save("default_model", selected)
        print(
            f"  {theme.ok(theme.glyph('check'))} Default model set to "
            f"{theme.gold(selected, bold=True)}"
        )

    elif command == "skills":
        if args.inspect:
            print(views.render_skill_detail(args.inspect))
        else:
            print(views.render_skills(args.query))

    elif command == "analyze":
        with widgets.Spinner(
            f"Inspecting {args.apk}...",
            color="cyan",
        ):
            report = inspector.inspect(args.apk)

        if args.find:
            hits = inspector.search_symbols(report, args.find)

            if not hits:
                print(theme.muted("no match"))
            elif theme.color_enabled():
                print("\n".join(f"  {theme.cyan(h)}" for h in hits))
            else:
                print("\n".join(hits))

            return 0

        if args.smali:
            show(inspector.analyze_smali(args.smali))

        if args.jadx:
            out = (
                config.home()
                / "data"
                / "decompiled"
                / report["sha256"][:16]
            )

            with widgets.Spinner(
                "Decompiling with JADX...",
                color="violet",
            ):
                result = inspector.decompile(args.apk, out, cfg.jadx)

            print(
                f"  {theme.muted('JADX:')} "
                f"ok={result['ok']} "
                f"sources={result.get('sources', 0)} -> {out}",
                file=sys.stderr,
            )

            if not result["ok"]:
                print(result.get("message", ""), file=sys.stderr)

            if result.get("sources"):
                report["findings"] += inspector.analyze_sources(out)

        report_text = inspector.markdown(report)

        if args.output:
            Path(args.output).write_text(
                report_text,
                encoding="utf-8",
            )

            if theme.color_enabled():
                print(views.render_apk_summary(report))
                print(
                    f"\n  {theme.ok(theme.glyph('check'))} "
                    f"Report written to {theme.cyan(args.output)}"
                )
            else:
                print(f"Report written to {args.output}")
        else:
            print(
                views.render_apk_summary(report)
                if theme.color_enabled()
                else report_text
            )

    elif command == "project":
        if not args.task:
            data = call(
                cfg,
                "GET",
                "/api/project",
                params={"path": str(Path(args.path).expanduser().resolve())},
            )

            if args.json:
                show(data)
            else:
                print(views.render_project_view(data))

            return 0

        return run_agent_cli(
            cfg,
            args.task,
            args.path,
            args.write,
            args.exec,
            args.model,
            as_json=args.json,
        )

    elif command == "config":
        if args.key and args.value is not None:
            config.save(args.key, args.value)

            print(
                f"  {theme.ok(theme.glyph('check'))} "
                f"Saved {theme.gold(args.key)} = "
                f"{theme.cyan(args.value)} "
                f"{theme.muted('(restart server to apply)')}"
            )
        else:
            print(views.render_config(cfg, args.key))

    elif command == "doctor":
        return doctor(cfg)

    elif command == "prompt":
        return _run_prompt_cli(args, cfg)

    elif command == "tools":
        return _run_tools_cli(args, cfg)

    return 0


def _render_prompt_scorecard(
    report: dict,
    title: str = "PROMPT SCORECARD",
) -> str:
    dims = report.get("dimensions", {})
    meta = f"lang={report['language']}  ~{report['tokens_est']} tok"

    lines = [
        f"{widgets.badge('GRADE ' + report['grade'], 'gold_hi', 'pill_gold')}  "
        f"{theme.cyan(str(report['score']) + '/100', bold=True)}  "
        f"{theme.muted(meta)}"
    ]

    lines.append("")

    for key, val in dims.items():
        filled = int(round(val / 5))
        bar = "█" * filled + "░" * (20 - filled)
        col = (
            "emerald"
            if val >= 78
            else ("gold_hi" if val >= 55 else "coral")
        )

        lines.append(
            f"  {theme.pad_ansi(theme.fg(key.capitalize(), 'soft'), 12)} "
            f"{theme.fg(bar, col)} {val:5.1f}"
        )

    if report.get("issues"):
        lines.append("")
        lines.append(theme.warn("Issues:", bold=True))

        for item in report["issues"][:5]:
            lines.append(f"  • {theme.fg(item, 'soft')}")

    if report.get("suggestions"):
        lines.append(theme.cyan("Suggestions:", bold=True))

        for suggestion in report["suggestions"][:5]:
            lines.append(f"  → {theme.fg(suggestion, 'soft')}")

    return widgets.panel(
        lines,
        title=title,
        border_color="gold_lo",
        title_color="gold_hi",
        icon=theme.glyph("spark"),
    )


def _run_prompt_cli(args, cfg) -> int:
    sub = args.prompt_cmd or "list"
    mem = Memory(config.home() / "data" / "phedev.db")

    try:
        if sub == "analyze":
            rep = analyze_prompt(args.text)

            if args.json:
                show(rep)
            else:
                print(_render_prompt_scorecard(rep))

            return 0

        if sub == "optimize":
            if args.llm:
                res = call(
                    cfg,
                    "POST",
                    "/api/prompts/optimize",
                    json={
                        "prompt": args.text,
                        "intent": args.intent,
                        "mode": args.mode,
                        "use_llm": True,
                        "profile": args.save or "",
                        "save": bool(args.save),
                    },
                )
            else:
                from phedev.agent.brain import detect_intent

                intent = args.intent or detect_intent(args.text)

                res = optimize_prompt(
                    args.text,
                    intent=intent,
                    mode=args.mode,
                    use_llm=False,
                )

                if args.save:
                    res["saved_version"] = mem.upsert_prompt_version(
                        args.save,
                        res["optimized"],
                        intent=intent,
                        score=res["after"]["score"],
                        breakdown=res["after"]["dimensions"],
                        source=res["source"],
                        notes=(
                            f"CLI optimize "
                            f"{res['before']['score']}->"
                            f"{res['after']['score']}"
                        ),
                    )

            if args.json:
                show(res)
            else:
                print(
                    _render_prompt_scorecard(
                        res["after"],
                        title=(
                            f"OPTIMIZED "
                            f"({res['before']['score']} → "
                            f"{res['after']['score']}, +{res['delta']})"
                        ),
                    )
                )
                print("\n" + res["optimized"])

            return 0

        if sub == "evolve":
            if args.llm:
                res = call(
                    cfg,
                    "POST",
                    "/api/prompts/evolve",
                    json={
                        "profile": args.profile,
                        "prompt": args.prompt,
                        "intent": args.intent,
                        "rounds": args.rounds,
                        "use_llm": True,
                        "auto_promote": not args.no_promote,
                    },
                )
            else:
                evolver = PromptEvolver(mem)
                res = evolver.evolve(
                    args.profile,
                    seed_prompt=args.prompt,
                    intent=args.intent,
                    rounds=args.rounds,
                    use_llm=False,
                    auto_promote=not args.no_promote,
                )

            if args.json:
                show(res)
            else:
                print(
                    _render_prompt_scorecard(
                        res["after"],
                        title=(
                            f"EVOLVED {args.profile} "
                            f"({res['baseline_score']} → "
                            f"{res['final_score']}, +{res['delta']})"
                        ),
                    )
                )

                for item in res["rounds"]:
                    mark = (
                        theme.ok("✓")
                        if item["accepted"]
                        else theme.muted("·")
                    )

                    print(
                        f"  {mark} Round {item['round']}: "
                        f"{item['before_score']} → "
                        f"{item['after_score']} ({item['reason']})"
                    )

                if res["promoted"]:
                    print(
                        f"\n  {theme.ok(theme.glyph('check'))} "
                        f"Promoted to v{res['new_version']['version']}"
                    )

            return 0

        if sub == "history":
            vers = mem.get_prompt_versions(args.profile)

            if not vers:
                raise CliError(
                    f"No versions found for profile: {args.profile}"
                )

            rows = [
                [
                    f"v{v['version']}",
                    f"{v['score']:.1f}",
                    v["source"],
                    f"{v['runs']}",
                    f"{v['avg_rating'] or '-'}",
                    v["notes"][:45],
                ]
                for v in vers
            ]

            print(
                widgets.table(
                    ["VER", "SCORE", "SOURCE", "RUNS", "RATE", "NOTES"],
                    rows,
                    title=f"PROFILE: {args.profile}",
                )
            )

            return 0

        if sub == "rollback":
            act = mem.activate_prompt_version(
                args.profile,
                args.version,
            )

            if not act:
                raise CliError(
                    f"Unknown profile/version: "
                    f"{args.profile} v{args.version}"
                )

            print(
                f"  {theme.ok(theme.glyph('check'))} "
                f"Activated {args.profile} v{args.version} "
                f"(score {act['score']})"
            )

            return 0

        profs = mem.list_prompt_profiles()

        if profs:
            rows = [
                [
                    p["name"],
                    p["intent"],
                    f"v{p['active_version']}",
                    f"{p['active_score'] or 0:.1f}",
                    str(p["version_count"]),
                ]
                for p in profs
            ]

            print(
                widgets.table(
                    ["PROFILE", "INTENT", "ACTIVE", "SCORE", "VERS"],
                    rows,
                    title="SAVED PROFILES",
                )
            )

        brows = [
            [b["id"], b["intent"], b["mode"], b["title"]]
            for b in list_blueprints()
        ]

        print(
            widgets.table(
                ["ID", "INTENT", "MODE", "TITLE"],
                brows,
                title="SMART BLUEPRINTS",
            )
        )

        return 0

    finally:
        mem.close()


def _make_project_tools(path: str) -> ProjectTools:
    """Create project tools using the current project directory."""
    try:
        root = Path(path).expanduser().resolve()
        if not root.exists():
            raise CliError(f"Project path does not exist: {root}")
        if not root.is_dir():
            raise CliError(f"Project path is not a directory: {root}")

        return ProjectTools(root, read_anywhere=True)

    except ToolError as exc:
        raise CliError(str(exc)) from exc


def _run_tools_cli(args, cfg) -> int:
    sub = args.tool_cmd

    if sub == "calc":
        show(smart_tools.safe_calc(args.expression))
        return 0

    if sub == "outline":
        project_tools = _make_project_tools(args.path)
        output = smart_tools.project_outline(project_tools)

        if args.json:
            show(output)
        else:
            print(smart_tools.format_outline_text(output))

        return 0

    if sub == "analyze":
        project_tools = _make_project_tools(args.root)
        info = smart_tools.analyze_code(
            project_tools,
            args.file,
        )

        if args.json:
            show(info)
        else:
            print(info["summary"])

            for issue in info["issues"][:20]:
                print(
                    f"  [{issue['severity'].upper()}] "
                    f"L{issue['line']}: {issue['message']}"
                )

        return 0

    if sub == "imports":
        project_tools = _make_project_tools(args.root)
        show(
            smart_tools.import_graph(
                project_tools,
                args.file,
            )
        )
        return 0

    if sub == "git":
        project_tools = _make_project_tools(args.path)
        show(smart_tools.git_status_summary(project_tools))
        return 0

    raise CliError(
        "Choose a tool: outline, analyze, imports, git, calc"
    )


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(
                encoding="utf-8",
                errors="replace",
            )

    args = parser().parse_args(argv)

    try:
        return run(args, config.load())

    except (
        CliError,
        ToolError,
        ModelError,
        KeyError,
        ValueError,
        OSError,
        httpx.HTTPError,
    ) as exc:
        print(
            f"  {theme.err('Error:')} {exc}",
            file=sys.stderr,
        )
        return 2

    except KeyboardInterrupt:
        return 130
