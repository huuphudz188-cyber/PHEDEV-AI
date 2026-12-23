"""FastAPI application: Ollama-style, OpenAI-style and PHEDEV management endpoints."""
from __future__ import annotations

import hmac
import itertools
import json
import queue
import tempfile
import threading
import time
import uuid
from contextlib import asynccontextmanager
from dataclasses import asdict
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from pydantic import BaseModel, Field

from phedev import __version__
from phedev.agent.brain import PhedevBrain, PromptLibrary, detect_intent
from phedev.android_lab import inspector
from phedev.config import Config, home, load
from phedev.engine import hardware
from phedev.engine.llama import EngineError, LlamaEngine
from phedev.engine.models import ModelError, ModelManager
from phedev.memory.store import Memory
from phedev.prompts import (
    PromptEvolver,
    analyze_prompt,
    list_blueprints,
    optimize_prompt,
)
from phedev.skills.router import SkillRegistry
from phedev.tools import smart_tools
from phedev.tools.workspace import ToolError, Workspace

LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1", "testserver"}


class Message(BaseModel):
    role: str = Field(pattern="^(system|user|assistant)$")
    content: str = Field(max_length=400_000)


class ChatIn(BaseModel):
    model: str | None = None
    messages: list[Message] = Field(min_length=1, max_length=200)
    stream: bool | None = None
    session_id: str | None = Field(None, max_length=100)
    max_tokens: int | None = Field(None, ge=1, le=32768)
    temperature: float | None = Field(None, ge=0, le=5)
    top_p: float | None = Field(None, ge=0, le=1)
    seed: int | None = None
    stop: str | list[str] | None = None
    response_format: dict | None = None
    options: dict | None = None
    auto_optimize: bool = False
    prompt_mode: str = "concise"


class GenerateIn(BaseModel):
    model: str | None = None
    prompt: str = Field(min_length=1, max_length=400_000)
    system: str | None = None
    stream: bool = True
    options: dict | None = None


class PullIn(BaseModel):
    name: str
    category: str = "general"
    confirm: bool = False


class EmbedIn(BaseModel):
    model: str | None = None
    input: str | list[str] | None = None
    prompt: str | None = None


class AgentIn(BaseModel):
    task: str = Field(min_length=1, max_length=50_000)
    workspace: str = "."
    allow_write: bool = False
    allow_exec: bool = False
    model: str | None = None


class ApproveIn(BaseModel):
    id: str


class NoteIn(BaseModel):
    kind: str = "project"
    content: str = Field(min_length=1, max_length=20_000)
    project: str = ""


class LoadIn(BaseModel):
    model: str


class PromptAnalyzeIn(BaseModel):
    prompt: str = Field(max_length=100_000)


class PromptOptimizeIn(BaseModel):
    prompt: str = Field(min_length=1, max_length=100_000)
    intent: str = ""
    mode: str = "auto"
    workspace: str = ""
    use_llm: bool = False
    model: str | None = None
    profile: str = ""
    save: bool = False


class PromptEvolveIn(BaseModel):
    profile: str = Field(min_length=1, max_length=80)
    prompt: str = Field("", max_length=100_000)
    intent: str = "code"
    rounds: int = Field(3, ge=1, le=6)
    use_llm: bool = False
    model: str | None = None
    auto_promote: bool = True
    max_tokens_budget: int = Field(1200, ge=150, le=8000)


class PromptActivateIn(BaseModel):
    version: int = Field(ge=1)


class PromptFeedbackIn(BaseModel):
    profile: str = Field(min_length=1, max_length=80)
    version: int = Field(ge=1)
    rating: float | None = Field(None, ge=1, le=5)
    success: bool | None = None
    task: str = Field("", max_length=500)
    outcome: str = Field("user_feedback", max_length=60)
    lesson: str = Field("", max_length=600)
    signals: list[str] = Field(default_factory=list)


class CalcIn(BaseModel):
    expression: str = Field(min_length=1, max_length=240)


def options_of(body) -> dict:
    opts = dict(body.options or {})
    if "num_predict" in opts:
        opts["max_tokens"] = opts.pop("num_predict")
    for key in ("max_tokens", "temperature", "top_p", "seed", "stop", "response_format"):
        value = getattr(body, key, None)
        if value is not None:
            opts[key] = value
    opts.pop("model", None)
    return opts


def create_app(cfg: Config | None = None, engine=None, root: Path | None = None) -> FastAPI:
    cfg = cfg or load()
    root = root or home()
    data = root / "data"
    models = ModelManager(root / "models")
    engine = engine or LlamaEngine(cfg, models, data / "logs")
    memory = Memory(data / "phedev.db")
    skills = SkillRegistry(Path(__file__).resolve().parents[1] / "skills" / "library")
    assets = Path(__file__).resolve().parents[2]
    evolver = PromptEvolver(memory, engine)
    brain = PhedevBrain(engine, memory, skills, PromptLibrary(assets / "prompts"),
                        data / "backups", cfg.max_agent_steps, cfg.exec_timeout, evolver=evolver)
    base = Path(cfg.workspace).expanduser() if cfg.workspace else data / "workspace"
    base.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()

    @asynccontextmanager
    async def lifespan(_app):
        yield
        engine.shutdown()
        memory.close()

    app = FastAPI(title="PHEDEV AI", version=__version__, lifespan=lifespan)

    @app.middleware("http")
    async def guard(request: Request, call_next):
        path = request.url.path
        host = request.headers.get("host", "")
        origin = request.headers.get("origin")
        if origin and urlsplit(origin).netloc != host:
            return JSONResponse({"error": "cross-origin request refused"}, 403)
        if cfg.api_key:
            if path.startswith(("/api/", "/v1/")):
                sent = request.headers.get("x-api-key") or \
                    request.headers.get("authorization", "").removeprefix("Bearer ")
                if not hmac.compare_digest(sent.encode(), cfg.api_key.encode()):
                    return JSONResponse({"error": "invalid or missing API key"}, 401)
        elif urlsplit("//" + host).hostname not in LOCAL_HOSTS:
            return JSONResponse({"error": "set an API key to use a non-local host name"}, 403)
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        if not path.startswith(("/docs", "/openapi")):
            response.headers["Content-Security-Policy"] = \
                "default-src 'self'; frame-ancestors 'none'"
        return response

    def fail(status: int):
        async def handler(_request, exc):
            return JSONResponse({"error": str(exc)}, status)
        return handler

    for kind, status in ((EngineError, 503), (ModelError, 400), (ToolError, 400),
                         (ValueError, 400), (httpx.HTTPError, 502)):
        app.add_exception_handler(kind, fail(status))

    def within_base(relative: str) -> Path:
        target = (base / relative).resolve()
        if target != base.resolve() and base.resolve() not in target.parents:
            raise ToolError(f"Path must be inside the configured workspace: {base}")
        return target

    def stream(request: Request, pieces, render, final):
        """Prime the generator so load errors become HTTP errors, then stream."""
        iterator = iter(pieces)
        first = next(iterator, None)
        ndjson = "application/x-ndjson" in request.headers.get("accept", "")

        def frame(obj) -> str:
            line = json.dumps(obj, ensure_ascii=False)
            return line + "\n" if ndjson else f"data: {line}\n\n"

        def body():
            collected = []
            try:
                for piece in itertools.chain([] if first is None else [first], iterator):
                    collected.append(piece)
                    yield frame(render(piece))
                yield frame(final("".join(collected)))
                if not ndjson:
                    yield "data: [DONE]\n\n"
            except (EngineError, ValueError) as exc:
                yield frame({"error": str(exc)})

        return StreamingResponse(body(), media_type="application/x-ndjson" if ndjson
                                 else "text/event-stream", headers={"Cache-Control": "no-cache"})

    def prepare(body: ChatIn) -> list[dict]:
        messages = [m.model_dump() for m in body.messages]
        if not body.session_id:
            return messages
        system = [m for m in messages if m["role"] == "system"]
        rest = [m for m in messages if m["role"] != "system"]
        history = memory.history(body.session_id)
        for message in rest:
            memory.add_message(body.session_id, message["role"], message["content"])
        return system + history + rest

    def remember(session: str | None, text: str) -> None:
        if session:
            memory.add_message(session, "assistant", text)

    @app.get("/health")
    def health():
        return {"status": "ok", "version": __version__, "model_loaded": engine.loaded()}

    @app.get("/api/tags")
    def tags():
        return {"models": [{"name": m.name, "model": m.name, "size": m.size,
                            "details": {"format": "gguf", "quantization_level": m.quantization,
                                        "family": m.category}} for m in models.list()]}

    @app.get("/api/models")
    def list_models():
        return {"models": [m.dict() for m in models.list()]}

    @app.get("/api/model/info")
    def model_info():
        return engine.info()

    @app.post("/api/load")
    def load_model(body: LoadIn):
        return engine.load(body.model)

    @app.post("/api/unload")
    def unload_model():
        engine.unload()
        return engine.info()

    @app.post("/api/chat")
    def chat(body: ChatIn, request: Request):
        messages = prepare(body)
        opt_meta = None
        if body.auto_optimize:
            for idx in range(len(messages) - 1, -1, -1):
                if messages[idx]["role"] == "user":
                    raw_text = messages[idx]["content"]
                    detected = detect_intent(raw_text)
                    matched = [s.name for s in skills.route(raw_text, limit=3)]
                    lessons = evolver.get_lessons_for(f"agent:{detected}", limit=2)
                    opt = optimize_prompt(
                        raw_text, intent=detected, mode=body.prompt_mode or "concise",
                        skills=matched, lessons=lessons, use_llm=False,
                    )
                    messages[idx] = {"role": "user", "content": opt["optimized"]}
                    opt_meta = {
                        "before_score": opt["before"]["score"],
                        "after_score": opt["after"]["score"],
                        "delta": opt["delta"],
                        "grade": opt["after"]["grade"],
                        "mode": opt["mode"],
                        "intent": opt["intent"],
                        "optimized": opt["optimized"],
                    }
                    break
        if body.stream is False:
            result = engine.chat(messages, model=body.model, **options_of(body))
            remember(body.session_id, result["content"])
            resp = {"model": result["model"], "done": True, "usage": result["usage"],
                    "message": {"role": "assistant", "content": result["content"]}}
            if opt_meta:
                resp["optimization"] = opt_meta
            return resp

        def final(text):
            remember(body.session_id, text)
            payload = {"done": True, "message": {"role": "assistant", "content": ""}}
            if opt_meta:
                payload["optimization"] = opt_meta
            return payload

        return stream(request, engine.chat_stream(messages, model=body.model, **options_of(body)),
                      lambda p: {"done": False, "message": {"role": "assistant", "content": p}},
                      final)

    @app.post("/api/generate")
    def generate(body: GenerateIn, request: Request):
        opts = options_of(body)
        if body.system:
            messages = [{"role": "system", "content": body.system},
                        {"role": "user", "content": body.prompt}]
            if body.stream:
                return stream(request, engine.chat_stream(messages, model=body.model, **opts),
                              lambda p: {"response": p, "done": False},
                              lambda _: {"response": "", "done": True})
            result = engine.chat(messages, model=body.model, **opts)
        else:
            result = engine.complete(body.prompt, model=body.model, **opts)
            if body.stream:  # raw completions are delivered as one chunk
                return stream(request, [result["content"]],
                              lambda p: {"response": p, "done": False},
                              lambda _: {"response": "", "done": True})
        return {"model": result["model"], "response": result["content"], "done": True}

    @app.post("/api/pull")
    def pull(body: PullIn):
        return models.pull(body.name, body.category, body.confirm)

    @app.post("/api/embeddings")
    def embeddings(body: EmbedIn):
        texts = body.input if body.input is not None else body.prompt
        if not texts:
            raise HTTPException(422, "input or prompt is required")
        single = isinstance(texts, str)
        vectors = engine.embed([texts] if single else texts, body.model)
        return {"embeddings": vectors, "embedding": vectors[0] if single else None}

    @app.get("/v1/models")
    def v1_models():
        return {"object": "list", "data": [{"id": m.name, "object": "model",
                                            "owned_by": "local"} for m in models.list()]}

    @app.post("/v1/chat/completions")
    def v1_chat(body: ChatIn, request: Request):
        messages = prepare(body)
        ident, created = "chatcmpl-" + uuid.uuid4().hex, int(time.time())

        def chunk(delta, reason=None):
            return {"id": ident, "object": "chat.completion.chunk", "created": created,
                    "model": body.model or "local",
                    "choices": [{"index": 0, "delta": delta, "finish_reason": reason}]}

        if body.stream:
            def final(text):
                remember(body.session_id, text)
                return chunk({}, "stop")

            return stream(request, engine.chat_stream(messages, model=body.model,
                          **options_of(body)), lambda p: chunk({"content": p}), final)
        result = engine.chat(messages, model=body.model, **options_of(body))
        remember(body.session_id, result["content"])
        return {"id": ident, "object": "chat.completion", "created": created,
                "model": result["model"], "usage": result["usage"],
                "choices": [{"index": 0, "finish_reason": result["finish_reason"],
                             "message": {"role": "assistant", "content": result["content"]}}]}

    @app.get("/api/skills")
    def list_skills(q: str = ""):
        if q:
            ranked = skills.search(q, 12)
            return {"skills": [s.dict() | {"score": score, "reasons": reasons}
                               for s, score, reasons in ranked]}
        return {"skills": [s.dict() for s in skills.skills.values()]}

    @app.get("/api/skills/{name}")
    def get_skill(name: str):
        if name not in skills.skills:
            raise HTTPException(404, "unknown skill")
        return skills.skills[name].dict() | {"body": skills.skills[name].body()}

    @app.post("/api/agent/run")
    def agent_run(body: AgentIn):
        return brain.run(body.task, str(within_base(body.workspace)), body.allow_write,
                         body.allow_exec, body.model)

    @app.post("/api/agent/stream")
    def agent_stream(body: AgentIn):
        ws_path = str(within_base(body.workspace))
        events: queue.Queue[dict | None] = queue.Queue()

        def worker() -> None:
            try:
                brain.run(body.task, ws_path, body.allow_write, body.allow_exec,
                          body.model, on_event=events.put)
            except (EngineError, ModelError, ToolError, ValueError, OSError) as exc:
                events.put({"type": "error", "error": str(exc)})
            except Exception as exc:
                events.put({"type": "error", "error": f"{type(exc).__name__}: {exc}"})
            finally:
                events.put(None)

        threading.Thread(target=worker, daemon=True).start()

        def body_stream():
            while True:
                item = events.get()
                if item is None:
                    yield "data: [DONE]\n\n"
                    break
                yield f"data: {json.dumps(item, ensure_ascii=False)}\n\n"

        return StreamingResponse(body_stream(), media_type="text/event-stream",
                                 headers={"Cache-Control": "no-cache"})

    @app.post("/api/agent/approve")
    def agent_approve(body: ApproveIn):
        return brain.approve(body.id)

    @app.post("/api/agent/reject")
    def agent_reject(body: ApproveIn):
        return brain.reject(body.id)

    @app.get("/api/project")
    def project(path: str = "."):
        workspace = Workspace(within_base(path), data / "backups")
        return {"root": str(workspace.root), "files": workspace.files(),
                "stack": workspace.detect_stack()}

    @app.get("/api/project/search")
    def project_search(q: str, project: str = ".", mode: str = "text",
                       glob: str = "", regex: bool = False, context: int = 0, limit: int = 40):
        workspace = Workspace(within_base(project), data / "backups")
        lim = max(1, min(int(limit), 100))
        if mode == "file":
            hits = workspace.find_files(q, limit=lim)
        elif mode == "symbol":
            hits = workspace.find_symbols(q, limit=lim, glob=glob)
        else:
            hits = workspace.search(q, limit=lim, regex=regex, glob=glob, context=context)
        return {"query": q, "mode": mode, "hits": hits, "count": len(hits)}

    @app.get("/api/project/file")
    def project_file(path: str, project: str = "."):
        return {"content": Workspace(within_base(project), data / "backups").read(path)}

    # --- Smart Prompt Studio & Self-Improvement Endpoints ---

    @app.get("/api/prompts/blueprints")
    def prompts_blueprints(intent: str = ""):
        return {"blueprints": list_blueprints(intent or None)}

    @app.post("/api/prompts/analyze")
    def prompts_analyze(body: PromptAnalyzeIn):
        return analyze_prompt(body.prompt)

    @app.post("/api/prompts/optimize")
    def prompts_optimize(body: PromptOptimizeIn):
        intent = body.intent or detect_intent(body.prompt)
        matched = [s.name for s in skills.route(body.prompt, limit=3)]
        ctx_hint = ""
        if body.workspace:
            ws = Workspace(within_base(body.workspace), data / "backups")
            st = ws.detect_stack()
            ctx_hint = f"Languages: {', '.join(st.get('languages', []))}; Manifests: {', '.join(st.get('manifests', [])) or 'none'}; Recommended check: {st.get('recommended') or 'none'}"
        profile_key = body.profile or f"agent:{intent}"
        lessons = evolver.get_lessons_for(profile_key, limit=4)
        res = optimize_prompt(
            body.prompt,
            intent=intent,
            mode=body.mode,
            skills=matched,
            context_hint=ctx_hint,
            lessons=lessons,
            engine=engine,
            model=body.model,
            use_llm=body.use_llm,
        )
        if body.save:
            target_profile = body.profile or f"custom:{intent}"
            ver = memory.upsert_prompt_version(
                target_profile,
                res["optimized"],
                intent=intent,
                score=res["after"]["score"],
                breakdown=res["after"]["dimensions"],
                source=res["source"],
                notes=f"Optimized from {res['before']['score']} -> {res['after']['score']} ({res['mode']})",
                activate=True,
            )
            res["saved_version"] = ver
        return res

    @app.post("/api/prompts/evolve")
    def prompts_evolve(body: PromptEvolveIn):
        return evolver.evolve(
            body.profile,
            seed_prompt=body.prompt,
            intent=body.intent,
            rounds=body.rounds,
            use_llm=body.use_llm,
            model=body.model,
            auto_promote=body.auto_promote,
            max_tokens_budget=body.max_tokens_budget,
        )

    @app.post("/api/prompts/evolve/stream")
    def prompts_evolve_stream(body: PromptEvolveIn):
        events: queue.Queue[dict | None] = queue.Queue()

        def worker() -> None:
            try:
                evolver.evolve(
                    body.profile,
                    seed_prompt=body.prompt,
                    intent=body.intent,
                    rounds=body.rounds,
                    use_llm=body.use_llm,
                    model=body.model,
                    auto_promote=body.auto_promote,
                    max_tokens_budget=body.max_tokens_budget,
                    on_event=events.put,
                )
            except Exception as exc:
                events.put({"type": "error", "error": f"{type(exc).__name__}: {exc}"})
            finally:
                events.put(None)

        threading.Thread(target=worker, daemon=True).start()

        def body_stream():
            while True:
                item = events.get()
                if item is None:
                    yield "data: [DONE]\n\n"
                    break
                yield f"data: {json.dumps(item, ensure_ascii=False)}\n\n"

        return StreamingResponse(body_stream(), media_type="text/event-stream",
                                 headers={"Cache-Control": "no-cache"})

    @app.get("/api/prompts/profiles")
    def prompts_profiles():
        return {"profiles": memory.list_prompt_profiles(), "blueprints": list_blueprints()}

    @app.get("/api/prompts/profiles/{name:path}")
    def prompts_profile_detail(name: str):
        versions = memory.get_prompt_versions(name)
        if not versions:
            raise HTTPException(404, "unknown prompt profile")
        active = memory.get_active_prompt(name)
        lessons = memory.recent_lessons(name, limit=20)
        return {"profile": name, "active": active, "versions": versions, "lessons": lessons}

    @app.post("/api/prompts/profiles/{name:path}/activate")
    def prompts_profile_activate(name: str, body: PromptActivateIn):
        activated = memory.activate_prompt_version(name, body.version)
        if not activated:
            raise HTTPException(404, "unknown profile or version")
        memory.audit("prompt_activate", f"{name} v{body.version}")
        return {"active": activated}

    @app.delete("/api/prompts/profiles/{name:path}")
    def prompts_profile_delete(name: str):
        if not memory.delete_prompt_profile(name):
            raise HTTPException(404, "unknown prompt profile")
        return {"deleted": name}

    @app.post("/api/prompts/feedback")
    def prompts_feedback(body: PromptFeedbackIn):
        res = memory.record_prompt_feedback(
            body.profile,
            body.version,
            task=body.task,
            outcome=body.outcome,
            success=body.success,
            rating=body.rating,
            signals=body.signals,
            lesson=body.lesson,
        )
        return res

    # --- Smart Engineering Tools Endpoints ---

    @app.get("/api/tools/outline")
    def tools_outline(project: str = ".", max_files: int = 35):
        ws = Workspace(within_base(project), data / "backups")
        lim = max(5, min(int(max_files), 80))
        data_out = smart_tools.project_outline(ws, max_files=lim)
        data_out["text"] = smart_tools.format_outline_text(data_out)
        return data_out

    @app.get("/api/tools/analyze")
    def tools_analyze(path: str, project: str = "."):
        ws = Workspace(within_base(project), data / "backups")
        return smart_tools.analyze_code(ws, path)

    @app.get("/api/tools/imports")
    def tools_imports(path: str, project: str = "."):
        ws = Workspace(within_base(project), data / "backups")
        return smart_tools.import_graph(ws, path)

    @app.get("/api/tools/git")
    def tools_git(project: str = "."):
        ws = Workspace(within_base(project), data / "backups")
        return smart_tools.git_status_summary(ws)

    @app.post("/api/tools/calc")
    def tools_calc(body: CalcIn):
        return smart_tools.safe_calc(body.expression)

    @app.get("/api/memory")
    def get_memory(q: str = "", session: str = ""):
        if session:
            return {"history": memory.history(session, 200)}
        if q:
            return {"results": memory.search(q)}
        return {"sessions": memory.sessions(), "notes": memory.notes()}

    @app.post("/api/memory")
    def add_memory(body: NoteIn):
        memory.add_note(body.kind, body.content, body.project)
        return {"status": "saved"}

    @app.delete("/api/memory")
    def delete_memory(session: str = "", note: int = 0, everything: bool = False):
        if session:
            memory.delete_session(session)
        elif note:
            memory.delete_note(note)
        elif everything:
            memory.wipe()
        else:
            raise HTTPException(422, "give session, note or everything=true")
        return {"status": "deleted"}

    @app.post("/api/apk/analyze")
    async def apk_analyze(request: Request, name: str = "upload.apk", decompile: bool = False):
        """Upload the APK as the raw request body."""
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / (Path(name.replace("\\", "/")).name or "upload.apk")
            size = 0
            with target.open("wb") as fh:
                async for part in request.stream():
                    size += len(part)
                    if size > inspector.MAX_APK:
                        raise HTTPException(413, "APK too large")
                    fh.write(part)
            report = await run_in_threadpool(inspector.inspect, target)
            if decompile:
                out = data / "decompiled" / report["sha256"][:16]
                report["jadx"] = await run_in_threadpool(inspector.decompile, target, out, cfg.jadx)
                if report["jadx"].get("sources"):
                    report["findings"] += await run_in_threadpool(inspector.analyze_sources, out)
        memory.audit("apk_analyze", report["sha256"])
        report["markdown"] = inspector.markdown(report)
        report["class_count"] = len(report["classes"])
        report["classes"] = dict(itertools.islice(report["classes"].items(), 500))
        return report

    @app.get("/api/monitor")
    def monitor():
        total, free = hardware.total_and_free_ram()
        return {"uptime": int(time.monotonic() - started), "ram_total": total, "ram_free": free,
                "gpu": hardware.gpu_name(), "engine": engine.info()}

    @app.get("/api/logs")
    def logs():
        path = data / "logs" / "llama-server.log"
        tail = ""
        if path.is_file():
            with path.open("rb") as fh:
                fh.seek(max(path.stat().st_size - 8000, 0))
                tail = fh.read().decode("utf-8", "replace")
        return {"engine": tail, "audit": memory.audit_log()}

    @app.get("/api/settings")
    def settings():
        values = asdict(cfg) | {"api_key": "(set)" if cfg.api_key else ""}
        return {"settings": values, "workspace": str(base), "change_with": "phedev config KEY VALUE"}

    @app.post("/api/shutdown")
    def shutdown():
        server = getattr(app.state, "server", None)
        if server is None:
            raise HTTPException(409, "not started by 'phedev server'")
        server.should_exit = True
        return {"status": "stopping"}

    web = assets / "web"

    @app.get("/")
    def index():
        return FileResponse(web / "index.html")

    @app.get("/web/{name}")
    def web_file(name: str):
        if name not in ("app.js", "style.css"):
            raise HTTPException(404)
        return FileResponse(web / name)

    return app
