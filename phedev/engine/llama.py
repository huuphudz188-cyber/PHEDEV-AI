"""LlamaEngine: supervises one llama.cpp `llama-server` child process.

Loader  = load()/unload(); ContextManager = fit_messages(); TokenManager = count_tokens();
Streaming = chat_stream(); GPUManager = the GPU->CPU fallback; Scheduler = the slot semaphore.
No response is ever synthesised here: every token comes from llama-server.
"""
from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

import httpx

from phedev.config import Config
from phedev.engine import hardware
from phedev.engine.models import Model, ModelManager


class EngineError(Exception):
    pass


class LlamaEngine:
    def __init__(self, cfg: Config, models: ModelManager, log_dir: Path):
        self.cfg, self.models = cfg, models
        self.log_path = log_dir / "llama-server.log"
        self.lock = threading.RLock()
        self.slots = threading.BoundedSemaphore(max(1, cfg.parallel))
        self.process: subprocess.Popen | None = None
        self.model: Model | None = None
        self.port = 0
        self.context = 0
        self.gpu_layers = 0
        self.active = 0

    def binary(self) -> str:
        found = self.cfg.llama_server or shutil.which("llama-server")
        if not found or not Path(found).is_file():
            raise EngineError("llama-server not found. Install llama.cpp, then run: "
                              "phedev config llama_server <path>")
        return str(found)

    def loaded(self) -> bool:
        return self.process is not None and self.process.poll() is None

    def info(self) -> dict:
        return {"loaded": self.loaded(), "model": self.model.dict() if self.loaded() else None,
                "context": self.context if self.loaded() else 0,
                "gpu_layers": self.gpu_layers if self.loaded() else 0, "active": self.active}

    def unload(self) -> None:
        with self.lock:
            if self.active:
                raise EngineError("Model is busy; try again when requests finish")
            self._kill()

    def shutdown(self) -> None:
        with self.lock:
            self._kill()

    def _kill(self) -> None:
        if self.process and self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(10)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(10)
        self.process, self.model = None, None

    def load(self, name: str) -> dict:
        with self.lock:
            model = self.models.get(name)
            if self.loaded() and self.model and self.model.path == model.path:
                return self.info()
            binary = self.binary()
            self.unload()
            hint = hardware.suggest(model.size)
            if hint["ram_free"] and model.size > hint["ram_free"]:
                raise EngineError(f"Not enough free RAM for {model.name}")
            self.context = self.cfg.context or hint["context"]
            tries = [0] if self.cfg.gpu_layers == 0 else \
                [999 if self.cfg.gpu_layers < 0 else self.cfg.gpu_layers, 0]
            error = ""
            for layers in tries:
                try:
                    self._start(binary, model, layers, hint)
                    self.model, self.gpu_layers = model, layers
                    return self.info()
                except EngineError as exc:
                    error = str(exc)
                    self._kill()
            raise EngineError(error)

    def _start(self, binary: str, model: Model, layers: int, hint: dict) -> None:
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
        parallel = max(1, self.cfg.parallel)
        command = [binary, "-m", model.path, "--host", "127.0.0.1", "--port", str(self.port),
                   "-c", str(self.context * parallel), "--parallel", str(parallel),
                   "-b", str(self.cfg.batch or hint["batch"]),
                   "-t", str(self.cfg.threads or hint["threads"]), "-ngl", str(layers)]
        if "embed" in model.name.lower():
            command += ["--embeddings"]
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ)
        env.pop("LLAMA_API_KEY", None)
        with self.log_path.open("wb") as log:
            self.process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT, env=env)
        deadline = time.monotonic() + self.cfg.load_timeout
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                tail = self.log_path.read_text("utf-8", "replace")[-800:]
                raise EngineError(f"llama-server exited ({self.process.returncode}): {tail}")
            try:
                if httpx.get(self._url("/health"), timeout=2, trust_env=False).status_code == 200:
                    return
            except httpx.HTTPError:
                pass
            time.sleep(0.2)
        raise EngineError("Timed out while loading the model")

    def _url(self, path: str) -> str:
        return f"http://127.0.0.1:{self.port}{path}"

    @contextmanager
    def slot(self, model: str | None) -> Iterator[None]:
        if not self.slots.acquire(timeout=self.cfg.queue_timeout):
            raise EngineError("Server is busy (queue timeout)")
        try:
            with self.lock:
                name = model or (self.model.name if self.loaded() else self.cfg.default_model)
                if not name:
                    name = self.models.route("chat", hardware.total_and_free_ram()[1]).name
                self.load(name)
                self.active += 1
            try:
                yield
            finally:
                with self.lock:
                    self.active -= 1
        finally:
            self.slots.release()

    def _post(self, path: str, body: dict) -> dict:
        try:
            r = httpx.post(self._url(path), json=body, timeout=self.cfg.request_timeout,
                           trust_env=False)
        except httpx.HTTPError as exc:
            raise EngineError(f"Inference failed: {type(exc).__name__}") from exc
        if r.status_code != 200:
            raise EngineError(f"llama-server {r.status_code}: {r.text[:400]}")
        return r.json()

    def count_tokens(self, text: str) -> int:
        return len(self._post("/tokenize", {"content": text})["tokens"])

    def fit_messages(self, messages: list[dict], reserve: int) -> list[dict]:
        """Drop old turns, then shorten system/observation text, until it fits."""
        kept = list(messages)
        budget = self.context - min(reserve, self.context // 2) - 32
        costs = [self.count_tokens(str(m.get("content", ""))) + 8 for m in kept]
        while sum(costs) > budget:
            index = next((i for i, m in enumerate(kept[:-1]) if m.get("role") != "system"), None)
            if index is not None:
                del kept[index], costs[index]
                continue
            # Không còn lượt cũ để bỏ: cắt phần giữa của system prompt / kết quả công cụ.
            # Không bao giờ tự cắt câu hỏi của người dùng.
            shrinkable = [
                i for i, m in enumerate(kept)
                if (m.get("role") == "system" or str(m.get("content", "")).startswith("Observation"))
                and len(str(m.get("content", ""))) > 600
            ]
            if not shrinkable:
                raise EngineError(f"Prompt does not fit the context of {self.context} tokens")
            index = max(shrinkable, key=lambda i: costs[i])
            text = str(kept[index]["content"])
            excess = sum(costs) - budget
            ratio = max(0.2, min(0.9, 1 - (excess + 64) / costs[index]))
            size = int(len(text) * ratio)
            head = size * 3 // 10
            text = text[:head] + "\n...[đã rút gọn]...\n" + text[len(text) - (size - head):]
            kept[index] = {**kept[index], "content": text}
            costs[index] = self.count_tokens(text) + 8
        return kept

    def _body(self, messages: list[dict], options: dict) -> dict:
        limit = int(options.get("max_tokens") or self.cfg.max_tokens)
        body = {"messages": self.fit_messages(messages, limit), "max_tokens": limit}
        for key in ("temperature", "top_p", "top_k", "seed", "stop", "response_format"):
            if options.get(key) is not None:
                body[key] = options[key]
        return body

    def chat(self, messages: list[dict], model: str | None = None, **options) -> dict:
        with self.slot(model):
            data = self._post("/v1/chat/completions", self._body(messages, options))
            choice = data["choices"][0]
            return {"content": choice["message"].get("content") or "", "model": self.model.name,
                    "finish_reason": choice.get("finish_reason"), "usage": data.get("usage", {})}

    def complete(self, prompt: str, model: str | None = None, **options) -> dict:
        """Raw completion (no chat template)."""
        with self.slot(model):
            body = {"prompt": prompt,
                    "n_predict": int(options.get("max_tokens") or self.cfg.max_tokens)}
            for key in ("temperature", "top_p", "top_k", "seed", "stop"):
                if options.get(key) is not None:
                    body[key] = options[key]
            data = self._post("/completion", body)
            return {"content": data.get("content", ""), "model": self.model.name}

    def chat_stream(self, messages: list[dict], model: str | None = None,
                    **options) -> Iterator[str]:
        with self.slot(model):
            body = self._body(messages, options) | {"stream": True}
            try:
                with httpx.stream("POST", self._url("/v1/chat/completions"), json=body,
                                  timeout=self.cfg.request_timeout, trust_env=False) as r:
                    if r.status_code != 200:
                        r.read()
                        raise EngineError(f"llama-server {r.status_code}: {r.text[:400]}")
                    for line in r.iter_lines():
                        if not line.startswith("data: "):
                            continue
                        if line == "data: [DONE]":
                            return
                        event = json.loads(line[6:])
                        if "error" in event:
                            raise EngineError(str(event["error"])[:400])
                        for choice in event.get("choices", []):
                            piece = choice.get("delta", {}).get("content")
                            if piece:
                                yield piece
                    raise EngineError("Stream ended before completion")
            except httpx.HTTPError as exc:
                raise EngineError(f"Stream failed: {type(exc).__name__}") from exc

    def embed(self, texts: list[str], model: str | None = None) -> list[list[float]]:
        with self.slot(model):
            data = self._post("/v1/embeddings", {"input": texts})
            return [item["embedding"] for item in data["data"]]
