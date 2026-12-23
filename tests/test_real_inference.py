"""REAL llama.cpp suite (random-weight tiny model). Needs llama-server + the gguf package."""
import json
import os
import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from phedev.config import Config
from phedev.server.app import create_app

SERVER = os.environ.get("PHEDEV_TEST_LLAMA") or shutil.which("llama-server")
pytestmark = pytest.mark.skipif(not SERVER, reason="llama-server not available")


@pytest.fixture(scope="module")
def api(tmp_path_factory):
    pytest.importorskip("gguf")
    from make_tiny_gguf import build
    root = tmp_path_factory.mktemp("real")
    (root / "models/general").mkdir(parents=True)
    build(str(root / "models/general/tiny-a-F32.gguf"), 1)
    build(str(root / "models/general/tiny-b-F32.gguf"), 2)
    cfg = Config(llama_server=SERVER, context=512, gpu_layers=-1, max_tokens=12,
                 max_agent_steps=4)
    with TestClient(create_app(cfg, root=root)) as client:
        yield client


def body(model="tiny-a-F32", **kw):
    return {"model": model, "messages": [{"role": "user", "content": "hello"}],
            "temperature": 0, "seed": 7} | kw


def test_load_chat_is_real_and_deterministic(api):
    a = api.post("/api/chat", json=body(stream=False))
    assert a.status_code == 200, a.text
    assert a.json()["usage"]["completion_tokens"] > 0
    b = api.post("/api/chat", json=body(stream=False))
    assert a.json()["message"] == b.json()["message"]
    assert api.get("/api/model/info").json()["loaded"] is True


def test_streaming(api):
    r = api.post("/v1/chat/completions", json=body(stream=True))
    events = [json.loads(x[6:]) for x in r.text.split("\n\n")
              if x.startswith("data: {")]
    assert not any("error" in e for e in events), r.text
    assert events[-1]["choices"][0]["finish_reason"] == "stop"


def test_generate(api):
    r = api.post("/api/generate", json={"model": "tiny-a-F32", "prompt": "abc", "stream": False})
    assert r.status_code == 200 and r.json()["done"], r.text


def test_model_switch_and_unload(api):
    assert api.post("/api/load", json={"model": "tiny-b-F32"}).json()["model"]["name"] \
        == "tiny-b-F32"
    assert api.post("/api/unload").json()["loaded"] is False


def test_context_overflow_is_an_error(api):
    r = api.post("/api/chat", json=body(stream=False) |
                 {"messages": [{"role": "user", "content": "xyz " * 2000}]})
    assert r.status_code == 503 and "context" in r.json()["error"]


def test_unknown_model(api):
    assert api.post("/api/chat", json=body("nope", stream=False)).status_code == 400


def test_agent_with_real_engine_never_claims_verified(api):
    r = api.post("/api/agent/run", json={"task": "hi", "model": "tiny-a-F32"})
    assert r.status_code in (200, 503), r.text
    if r.status_code == 200:
        assert r.json()["verified"] is False
