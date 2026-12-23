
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
from phedev.tools.workspace import ProjectTools, ToolError


LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1", "testserver"}


# ============================================================
# REQUEST MODELS
# ============================================================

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


# ============================================================
# HELPERS
# ============================================================

def options_of(body) -> dict:
    opts = dict(body.options or {})

    if "num_predict" in opts:
        opts["max_tokens"] = opts.pop("num_predict")

    for key in (
        "max_tokens",
        "temperature",
        "top_p",
        "seed",
        "stop",
        "response_format",
    ):
        value = getattr(body, key, None)
        if value is not None:
            opts[key] = value

    opts.pop("model", None)
    return opts


def create_app(
    cfg: Config | None = None,
    engine=None,
    root: Path | None = None,
) -> FastAPI:

    cfg = cfg or load()
    root = Path(root or home()).expanduser().resolve()

    data = root / "data"
    data.mkdir(parents=True, exist_ok=True)

    models = ModelManager(root / "models")
    engine = engine or LlamaEngine(cfg, models, data / "logs")

    memory = Memory(data / "phedev.db")

    skills = SkillRegistry(
        Path(__file__).resolve().parents[1] / "skills" / "library"
    )

    assets = Path(__file__).resolve().parents[2]

    evolver = PromptEvolver(memory, engine)

    # Chỉ mở đọc ngoài workspace khi server nghe nội bộ máy.
    read_anywhere = bool(cfg.allow_outside) and cfg.host in LOCAL_HOSTS

    brain = PhedevBrain(
        engine,
        memory,
        skills,
        PromptLibrary(assets / "prompts"),
        data / "backups",
        cfg.max_agent_steps,
        cfg.exec_timeout,
        evolver=evolver,
        read_anywhere=read_anywhere,
    )

    configured_base = (
        Path(cfg.workspace).expanduser()
        if cfg.workspace
        else data / "workspace"
    )

    base = configured_base.resolve()
    base.mkdir(parents=True, exist_ok=True)

    started = time.monotonic()

    # --------------------------------------------------------
    # ProjectTools factory
    # --------------------------------------------------------

    def within_base(relative: str = ".") -> Path:
        """
        Resolve a project path. Paths outside the workspace are accepted
        only when read_anywhere is enabled (local server).
        """
        raw = Path(relative or ".").expanduser()

        if raw.is_absolute():
            target = raw.resolve()
        else:
            target = (base / raw).resolve()

        resolved_base = base.resolve()

        if not read_anywhere and not target.is_relative_to(resolved_base):
            raise ToolError(
                f"Path must be inside the configured workspace: {resolved_base}"
            )

        return target

    def project_tools(relative: str = ".") -> ProjectTools:
        """
        Create ProjectTools for a directory inside configured workspace.
        No Workspace class is used.
        """
        target = within_base(relative)

        if not target.exists():
            raise ToolError(f"Project path does not exist: {target}")

        if not target.is_dir():
            raise ToolError(f"Project path is not a directory: {target}")

        return ProjectTools(target, read_anywhere=read_anywhere)

    # --------------------------------------------------------
    # Lifespan
    # --------------------------------------------------------

    @asynccontextmanager
    async def lifespan(_app):
        try:
            yield
        finally:
            try:
                engine.shutdown()
            finally:
                memory.close()

    app = FastAPI(
        title="PHEDEV AI",
        version=__version__,
        lifespan=lifespan,
    )

    # --------------------------------------------------------
    # Middleware
    # --------------------------------------------------------

    @app.middleware("http")
    async def guard(request: Request, call_next):
        path = request.url.path
        host = request.headers.get("host", "")
        origin = request.headers.get("origin")

        if origin and urlsplit(origin).netloc != host:
            return JSONResponse(
                {"error": "cross-origin request refused"},
                status_code=403,
            )

        if cfg.api_key:
            if path.startswith(("/api/", "/v1/")):
                sent = (
                    request.headers.get("x-api-key")
                    or request.headers.get(
                        "authorization", ""
                    ).removeprefix("Bearer ")
                )

                sent_bytes = sent.encode("utf-8")
                expected_bytes = cfg.api_key.encode("utf-8")

                if not hmac.compare_digest(sent_bytes, expected_bytes):
                    return JSONResponse(
                        {"error": "invalid or missing API key"},
                        status_code=401,
                    )

        elif urlsplit("//" + host).hostname not in LOCAL_HOSTS:
            return JSONResponse(
                {
                    "error": (
                        "set an API key to use a non-local host name"
                    )
                },
                status_code=403,
            )

        response = await call_next(request)

        response.headers["X-Content-Type-Options"] = "nosniff"

        if not path.startswith(("/docs", "/openapi")):
            response.headers["Content-Security-Policy"] = (
                "default-src 'self'; frame-ancestors 'none'"
            )

        return response

    # --------------------------------------------------------
    # Exception handlers
    # --------------------------------------------------------

    def fail(status: int):
        async def handler(_request, exc):
            return JSONResponse(
                {"error": str(exc)},
                status_code=status,
            )

        return handler

    for kind, status in (
        (EngineError, 503),
        (ModelError, 400),
        (ToolError, 400),
        (ValueError, 400),
        (httpx.HTTPError, 502),
    ):
        app.add_exception_handler(kind, fail(status))

    # --------------------------------------------------------
    # Streaming helper
    # --------------------------------------------------------

    def stream(request: Request, pieces, render, final):
        """Prime the generator so load errors become HTTP errors."""
        iterator = iter(pieces)

        try:
            first = next(iterator, None)
        except (EngineError, ValueError) as exc:
            raise HTTPException(503, str(exc)) from exc

        ndjson = (
            "application/x-ndjson"
            in request.headers.get("accept", "")
        )

        def frame(obj) -> str:
            line = json.dumps(obj, ensure_ascii=False)

            if ndjson:
                return line + "\n"

            return f"data: {line}\n\n"

        def body():
            collected = []

            try:
                pieces_to_send = (
                    itertools.chain(
                        [] if first is None else [first],
                        iterator,
                    )
                )

                for piece in pieces_to_send:
                    collected.append(piece)
                    yield frame(render(piece))

                yield frame(final("".join(collected)))

                if not ndjson:
                    yield "data: [DONE]\n\n"

            except (EngineError, ValueError) as exc:
                yield frame({"error": str(exc)})

        return StreamingResponse(
            body(),
            media_type=(
                "application/x-ndjson"
                if ndjson
                else "text/event-stream"
            ),
            headers={"Cache-Control": "no-cache"},
        )

    # --------------------------------------------------------
    # Conversation memory
    # --------------------------------------------------------

    def prepare(body: ChatIn) -> list[dict]:
        messages = [
            message.model_dump()
            for message in body.messages
        ]

        if not body.session_id:
            return messages

        system = [
            message
            for message in messages
            if message["role"] == "system"
        ]

        rest = [
            message
            for message in messages
            if message["role"] != "system"
        ]

        history = memory.history(body.session_id)

        for message in rest:
            memory.add_message(
                body.session_id,
                message["role"],
                message["content"],
            )

        return system + history + rest

    def remember(session: str | None, content: str) -> None:
        if session:
            memory.add_message(
                session,
                "assistant",
                content,
            )

    # ========================================================
    # HEALTH AND MODEL ENDPOINTS
    # ========================================================

    @app.get("/health")
    def health():
        return {
            "status": "ok",
            "version": __version__,
            "model_loaded": engine.loaded(),
        }

    @app.get("/api/tags")
    def tags():
        return {
            "models": [
                {
                    "name": model.name,
                    "model": model.name,
                    "size": model.size,
                    "details": {
                        "format": "gguf",
                        "quantization_level": model.quantization,
                        "family": model.category,
                    },
                }
                for model in models.list()
            ]
        }

    @app.get("/api/models")
    def list_models():
        return {
            "models": [
                model.dict()
                for model in models.list()
            ]
        }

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

    # ========================================================
    # OLLAMA-STYLE CHAT
    # ========================================================

    @app.post("/api/chat")
    def chat(body: ChatIn, request: Request):
        messages = prepare(body)
        opt_meta = None

        if body.auto_optimize:
            for idx in range(len(messages) - 1, -1, -1):
                if messages[idx]["role"] != "user":
                    continue

                raw_text = messages[idx]["content"]
                detected = detect_intent(raw_text)

                matched = [
                    skill.name
                    for skill in skills.route(raw_text, limit=3)
                ]

                lessons = evolver.get_lessons_for(
                    f"agent:{detected}",
                    limit=2,
                )

                opt = optimize_prompt(
                    raw_text,
                    intent=detected,
                    mode=body.prompt_mode or "concise",
                    skills=matched,
                    lessons=lessons,
                    use_llm=False,
                )

                messages[idx] = {
                    "role": "user",
                    "content": opt["optimized"],
                }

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
            result = engine.chat(
                messages,
                model=body.model,
                **options_of(body),
            )

            remember(body.session_id, result["content"])

            response = {
                "model": result["model"],
                "done": True,
                "usage": result["usage"],
                "message": {
                    "role": "assistant",
                    "content": result["content"],
                },
            }

            if opt_meta:
                response["optimization"] = opt_meta

            return response

        def final_chat(content):
            remember(body.session_id, content)

            payload = {
                "done": True,
                "message": {
                    "role": "assistant",
                    "content": "",
                },
            }

            if opt_meta:
                payload["optimization"] = opt_meta

            return payload

        return stream(
            request,
            engine.chat_stream(
                messages,
                model=body.model,
                **options_of(body),
            ),
            lambda piece: {
                "done": False,
                "message": {
                    "role": "assistant",
                    "content": piece,
                },
            },
            final_chat,
        )

    # ========================================================
    # OLLAMA-STYLE GENERATE
    # ========================================================

    @app.post("/api/generate")
    def generate(body: GenerateIn, request: Request):
        opts = options_of(body)

        if body.system:
            messages = [
                {
                    "role": "system",
                    "content": body.system,
                },
                {
                    "role": "user",
                    "content": body.prompt,
                },
            ]

            if body.stream:
                return stream(
                    request,
                    engine.chat_stream(
                        messages,
                        model=body.model,
                        **opts,
                    ),
                    lambda piece: {
                        "response": piece,
                        "done": False,
                    },
                    lambda _: {
                        "response": "",
                        "done": True,
                    },
                )

            result = engine.chat(
                messages,
                model=body.model,
                **opts,
            )

        else:
            result = engine.complete(
                body.prompt,
                model=body.model,
                **opts,
            )

            if body.stream:
                return stream(
                    request,
                    [result["content"]],
                    lambda piece: {
                        "response": piece,
                        "done": False,
                    },
                    lambda _: {
                        "response": "",
                        "done": True,
                    },
                )

        return {
            "model": result["model"],
            "response": result["content"],
            "done": True,
        }

    @app.post("/api/pull")
    def pull(body: PullIn):
        return models.pull(
            body.name,
            body.category,
            body.confirm,
        )

    @app.post("/api/embeddings")
    def embeddings(body: EmbedIn):
        texts = (
            body.input
            if body.input is not None
            else body.prompt
        )

        if not texts:
            raise HTTPException(
                422,
                "input or prompt is required",
            )

        single = isinstance(texts, str)

        vectors = engine.embed(
            [texts] if single else texts,
            body.model,
        )

        return {
            "embeddings": vectors,
            "embedding": vectors[0] if single else None,
        }

    # ========================================================
    # OPENAI-COMPATIBLE ENDPOINTS
    # ========================================================

    @app.get("/v1/models")
    def v1_models():
        return {
            "object": "list",
            "data": [
                {
                    "id": model.name,
                    "object": "model",
                    "owned_by": "local",
                }
                for model in models.list()
            ],
        }

    @app.post("/v1/chat/completions")
    def v1_chat(body: ChatIn, request: Request):
        messages = prepare(body)

        ident = "chatcmpl-" + uuid.uuid4().hex
        created = int(time.time())

        def chunk(delta, reason=None):
            return {
                "id": ident,
                "object": "chat.completion.chunk",
                "created": created,
                "model": body.model or "local",
                "choices": [
                    {
                        "index": 0,
                        "delta": delta,
                        "finish_reason": reason,
                    }
                ],
            }

        if body.stream:
            def final_openai(content):
                remember(body.session_id, content)
                return chunk({}, "stop")

            return stream(
                request,
                engine.chat_stream(
                    messages,
                    model=body.model,
                    **options_of(body),
                ),
                lambda piece: chunk({"content": piece}),
                final_openai,
            )

        result = engine.chat(
            messages,
            model=body.model,
            **options_of(body),
        )

        remember(body.session_id, result["content"])

        return {
            "id": ident,
            "object": "chat.completion",
            "created": created,
            "model": result["model"],
            "usage": result["usage"],
            "choices": [
                {
                    "index": 0,
                    "finish_reason": result["finish_reason"],
                    "message": {
                        "role": "assistant",
                        "content": result["content"],
                    },
                }
            ],
        }

    # ========================================================
    # SKILLS
    # ========================================================

    @app.get("/api/skills")
    def list_skills(q: str = ""):
        if q:
            ranked = skills.search(q, 12)

            return {
                "skills": [
                    skill.dict()
                    | {
                        "score": score,
                        "reasons": reasons,
                    }
                    for skill, score, reasons in ranked
                ]
            }

        return {
            "skills": [
                skill.dict()
                for skill in skills.skills.values()
            ]
        }

    @app.get("/api/skills/{name}")
    def get_skill(name: str):
        if name not in skills.skills:
            raise HTTPException(404, "unknown skill")

        skill = skills.skills[name]

        return skill.dict() | {
            "body": skill.body(),
        }

    # ========================================================
    # AGENT
    # ========================================================

    @app.post("/api/agent/run")
    def agent_run(body: AgentIn):
        workspace_path = within_base(body.workspace)

        return brain.run(
            body.task,
            str(workspace_path),
            body.allow_write,
            body.allow_exec,
            body.model,
        )

    @app.post("/api/agent/stream")
    def agent_stream(body: AgentIn):
        workspace_path = str(within_base(body.workspace))
        events: queue.Queue[dict | None] = queue.Queue()

        def worker():
            try:
                brain.run(
                    body.task,
                    workspace_path,
                    body.allow_write,
                    body.allow_exec,
                    body.model,
                    on_event=events.put,
                )

            except (
                EngineError,
                ModelError,
                ToolError,
                ValueError,
                OSError,
            ) as exc:
                events.put({
                    "type": "error",
                    "error": str(exc),
                })

            except Exception as exc:
                events.put({
                    "type": "error",
                    "error": f"{type(exc).__name__}: {exc}",
                })

            finally:
                events.put(None)

        threading.Thread(
            target=worker,
            daemon=True,
        ).start()

        def body_stream():
            while True:
                item = events.get()

                if item is None:
                    yield "data: [DONE]\n\n"
                    break

                yield (
                    "data: "
                    + json.dumps(item, ensure_ascii=False)
                    + "\n\n"
                )

        return StreamingResponse(
            body_stream(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache"},
        )

    @app.post("/api/agent/approve")
    def agent_approve(body: ApproveIn):
        return brain.approve(body.id)

    @app.post("/api/agent/reject")
    def agent_reject(body: ApproveIn):
        return brain.reject(body.id)

    # ========================================================
    # PROJECT ENDPOINTS - ProjectTools ONLY
    # ========================================================

    @app.get("/api/project")
    def project(path: str = "."):
        tools = project_tools(path)

        return {
            "root": str(tools.root),
            "files": tools.files(),
            "stack": tools.detect_stack(),
        }

    @app.get("/api/project/search")
    def project_search(
        q: str,
        project: str = ".",
        mode: str = "text",
        glob: str = "",
        regex: bool = False,
        context: int = 0,
        limit: int = 40,
    ):
        tools = project_tools(project)
        lim = max(1, min(int(limit), 100))

        if mode == "file":
            hits = tools.find_files(
                q,
                limit=lim,
            )

        elif mode == "symbol":
            hits = tools.find_symbols(
                q,
                limit=lim,
                glob=glob,
            )

        elif mode == "text":
            hits = tools.search(
                q,
                limit=lim,
                regex=regex,
                glob=glob,
                context=context,
            )

        else:
            raise HTTPException(
                422,
                "mode must be text, file or symbol",
            )

        return {
            "query": q,
            "mode": mode,
            "hits": hits,
            "count": len(hits),
        }

    @app.get("/api/project/file")
    def project_file(
        path: str,
        project: str = ".",
    ):
        tools = project_tools(project)

        return {
            "content": tools.read(path),
        }

    @app.get("/api/project/read-all")
    def project_read_all(
        path: str = ".",
        project: str = ".",
        limit: int = 50,
        glob: str = "",
    ):
        tools = project_tools(project)
        lim = max(1, min(int(limit), 500))

        return tools.read_all(
            path,
            limit=lim,
            glob=glob,
        )

    @app.get("/api/tools/read-directory")
    def tools_read_directory(
        path: str = ".",
        limit: int = 50,
        glob: str = "",
    ):
        """
        List/read directory entries from the configured project root.
        Outside cfg.workspace is allowed only for a local server.
        """
        tools = project_tools(path)
        lim = max(1, min(int(limit), 500))

        return tools.read_directory(
            max_files=lim,
            glob=glob,
        )

    # ========================================================
    # PROMPT STUDIO
    # ========================================================

    @app.get("/api/prompts/blueprints")
    def prompts_blueprints(intent: str = ""):
        return {
            "blueprints": list_blueprints(intent or None),
        }

    @app.post("/api/prompts/analyze")
    def prompts_analyze(body: PromptAnalyzeIn):
        return analyze_prompt(body.prompt)

    @app.post("/api/prompts/optimize")
    def prompts_optimize(body: PromptOptimizeIn):
        intent = (
            body.intent
            or detect_intent(body.prompt)
        )

        matched = [
            skill.name
            for skill in skills.route(
                body.prompt,
                limit=3,
            )
        ]

        context_hint = ""

        if body.workspace:
            tools = project_tools(body.workspace)
            stack = tools.detect_stack()

            context_hint = (
                f"Languages: "
                f"{', '.join(stack.get('languages', []))}; "
                f"Manifests: "
                f"{', '.join(stack.get('manifests', [])) or 'none'}; "
                f"Recommended check: "
                f"{stack.get('recommended') or 'none'}"
            )

        profile_key = (
            body.profile
            or f"agent:{intent}"
        )

        lessons = evolver.get_lessons_for(
            profile_key,
            limit=4,
        )

        result = optimize_prompt(
            body.prompt,
            intent=intent,
            mode=body.mode,
            skills=matched,
            context_hint=context_hint,
            lessons=lessons,
            engine=engine,
            model=body.model,
            use_llm=body.use_llm,
        )

        if body.save:
            target_profile = (
                body.profile
                or f"custom:{intent}"
            )

            version = memory.upsert_prompt_version(
                target_profile,
                result["optimized"],
                intent=intent,
                score=result["after"]["score"],
                breakdown=result["after"]["dimensions"],
                source=result["source"],
                notes=(
                    f"Optimized from "
                    f"{result['before']['score']} -> "
                    f"{result['after']['score']} "
                    f"({result['mode']})"
                ),
                activate=True,
            )

            result["saved_version"] = version

        return result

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

        def worker():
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
                events.put({
                    "type": "error",
                    "error": f"{type(exc).__name__}: {exc}",
                })

            finally:
                events.put(None)

        threading.Thread(
            target=worker,
            daemon=True,
        ).start()

        def body_stream():
            while True:
                item = events.get()

                if item is None:
                    yield "data: [DONE]\n\n"
                    break

                yield (
                    "data: "
                    + json.dumps(item, ensure_ascii=False)
                    + "\n\n"
                )

        return StreamingResponse(
            body_stream(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache"},
        )

    @app.get("/api/prompts/profiles")
    def prompts_profiles():
        return {
            "profiles": memory.list_prompt_profiles(),
            "blueprints": list_blueprints(),
        }

    @app.get("/api/prompts/profiles/{name:path}")
    def prompts_profile_detail(name: str):
        versions = memory.get_prompt_versions(name)

        if not versions:
            raise HTTPException(
                404,
                "unknown prompt profile",
            )

        return {
            "profile": name,
            "active": memory.get_active_prompt(name),
            "versions": versions,
            "lessons": memory.recent_lessons(
                name,
                limit=20,
            ),
        }

    @app.post("/api/prompts/profiles/{name:path}/activate")
    def prompts_profile_activate(
        name: str,
        body: PromptActivateIn,
    ):
        activated = memory.activate_prompt_version(
            name,
            body.version,
        )

        if not activated:
            raise HTTPException(
                404,
                "unknown profile or version",
            )

        memory.audit(
            "prompt_activate",
            f"{name} v{body.version}",
        )

        return {
            "active": activated,
        }

    @app.delete("/api/prompts/profiles/{name:path}")
    def prompts_profile_delete(name: str):
        if not memory.delete_prompt_profile(name):
            raise HTTPException(
                404,
                "unknown prompt profile",
            )

        return {
            "deleted": name,
        }

    @app.post("/api/prompts/feedback")
    def prompts_feedback(body: PromptFeedbackIn):
        return memory.record_prompt_feedback(
            body.profile,
            body.version,
            task=body.task,
            outcome=body.outcome,
            success=body.success,
            rating=body.rating,
            signals=body.signals,
            lesson=body.lesson,
        )

    # ========================================================
    # SMART ENGINEERING TOOLS
    # ========================================================

    @app.get("/api/tools/outline")
    def tools_outline(
        project: str = ".",
        max_files: int = 35,
    ):
        tools = project_tools(project)
        lim = max(5, min(int(max_files), 80))

        result = smart_tools.project_outline(
            tools,
            max_files=lim,
        )

        result["text"] = smart_tools.format_outline_text(
            result
        )

        return result

    @app.get("/api/tools/analyze")
    def tools_analyze(
        path: str,
        project: str = ".",
    ):
        tools = project_tools(project)

        return smart_tools.analyze_code(
            tools,
            path,
        )

    @app.get("/api/tools/imports")
    def tools_imports(
        path: str,
        project: str = ".",
    ):
        tools = project_tools(project)

        return smart_tools.import_graph(
            tools,
            path,
        )

    @app.get("/api/tools/git")
    def tools_git(project: str = "."):
        tools = project_tools(project)

        return smart_tools.git_status_summary(
            tools,
        )

    @app.post("/api/tools/calc")
    def tools_calc(body: CalcIn):
        return smart_tools.safe_calc(
            body.expression,
        )

    # ========================================================
    # MEMORY
    # ========================================================

    @app.get("/api/memory")
    def get_memory(
        q: str = "",
        session: str = "",
    ):
        if session:
            return {
                "history": memory.history(
                    session,
                    200,
                )
            }

        if q:
            return {
                "results": memory.search(q),
            }

        return {
            "sessions": memory.sessions(),
            "notes": memory.notes(),
        }

    @app.post("/api/memory")
    def add_memory(body: NoteIn):
        memory.add_note(
            body.kind,
            body.content,
            body.project,
        )

        return {
            "status": "saved",
        }

    @app.delete("/api/memory")
    def delete_memory(
        session: str = "",
        note: int = 0,
        everything: bool = False,
    ):
        if session:
            memory.delete_session(session)

        elif note:
            memory.delete_note(note)

        elif everything:
            memory.wipe()

        else:
            raise HTTPException(
                422,
                "give session, note or everything=true",
            )

        return {
            "status": "deleted",
        }

    # ========================================================
    # ANDROID APK / JADX
    # ========================================================

    @app.post("/api/apk/analyze")
    async def apk_analyze(
        request: Request,
        name: str = "upload.apk",
        decompile: bool = False,
    ):
        """Upload APK as the raw request body."""

        safe_name = (
            Path(name.replace("\\", "/")).name
            or "upload.apk"
        )

        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / safe_name
            size = 0

            with target.open("wb") as file_handle:
                async for part in request.stream():
                    size += len(part)

                    if size > inspector.MAX_APK:
                        raise HTTPException(
                            413,
                            "APK too large",
                        )

                    file_handle.write(part)

            report = await run_in_threadpool(
                inspector.inspect,
                target,
            )

            if decompile:
                output = (
                    data
                    / "decompiled"
                    / report["sha256"][:16]
                )

                report["jadx"] = await run_in_threadpool(
                    inspector.decompile,
                    target,
                    output,
                    cfg.jadx,
                )

                if report["jadx"].get("sources"):
                    report["findings"] += await run_in_threadpool(
                        inspector.analyze_sources,
                        output,
                    )

        memory.audit(
            "apk_analyze",
            report["sha256"],
        )

        report["markdown"] = inspector.markdown(report)
        report["class_count"] = len(report["classes"])

        report["classes"] = dict(
            itertools.islice(
                report["classes"].items(),
                500,
            )
        )

        return report

    # ========================================================
    # MONITOR
    # ========================================================

    @app.get("/api/monitor")
    def monitor():
        total, free = hardware.total_and_free_ram()

        return {
            "uptime": int(time.monotonic() - started),
            "ram_total": total,
            "ram_free": free,
            "gpu": hardware.gpu_name(),
            "engine": engine.info(),
        }

    # ========================================================
    # LOGS
    # ========================================================

    @app.get("/api/logs")
    def logs():
        path = data / "logs" / "llama-server.log"
        tail = ""

        if path.is_file():
            with path.open("rb") as file_handle:
                file_handle.seek(
                    max(path.stat().st_size - 8000, 0)
                )

                tail = file_handle.read().decode(
                    "utf-8",
                    "replace",
                )

        return {
            "engine": tail,
            "audit": memory.audit_log(),
        }

    # ========================================================
    # SETTINGS
    # ========================================================

    @app.get("/api/settings")
    def settings():
        values = asdict(cfg) | {
            "api_key": "(set)" if cfg.api_key else "",
        }

        return {
            "settings": values,
            "workspace": str(base),
            "change_with": "phedev config KEY VALUE",
        }

    # ========================================================
    # SERVER SHUTDOWN
    # ========================================================

    @app.post("/api/shutdown")
    def shutdown():
        server = getattr(
            app.state,
            "server",
            None,
        )

        if server is None:
            raise HTTPException(
                409,
                "not started by 'phedev server'",
            )

        server.should_exit = True

        return {
            "status": "stopping",
        }

    # ========================================================
    # WEB UI
    # ========================================================

    web = assets / "web"

    @app.get("/")
    def index():
        index_file = web / "index.html"

        if not index_file.is_file():
            raise HTTPException(
                404,
                "Web UI index.html not found",
            )

        return FileResponse(index_file)

    @app.get("/web/{name}")
    def web_file(name: str):
        if name not in (
            "app.js",
            "style.css",
        ):
            raise HTTPException(404)

        target = web / name

        if not target.is_file():
            raise HTTPException(
                404,
                "Web asset not found",
            )

        return FileResponse(target)

    return app
