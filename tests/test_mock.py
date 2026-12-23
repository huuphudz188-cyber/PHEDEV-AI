"""MOCK suite: the inference engine is a scripted fake. No model is involved."""
import json

import pytest
from fastapi.testclient import TestClient

from phedev.agent.brain import PhedevBrain, PromptLibrary, parse_action
from phedev.cli.main import main
from phedev.config import Config
from phedev.engine.models import ModelError, ModelManager
from phedev.memory.store import Memory, redact
from phedev.server.app import create_app
from phedev.skills.router import SkillRegistry
from phedev.tools.workspace import ToolError, Workspace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class FakeEngine:
    def __init__(self, replies=()):
        self.replies = list(replies)

    def loaded(self):
        return False

    def info(self):
        return {"loaded": False}

    def shutdown(self):
        pass

    def chat(self, messages, model=None, **options):
        text = self.replies.pop(0) if self.replies else "mock reply"
        return {"content": text, "model": "mock", "usage": {}, "finish_reason": "stop"}

    def chat_stream(self, messages, model=None, **options):
        yield from ("mock ", "stream")


def brain(tmp_path, replies):
    return PhedevBrain(FakeEngine(replies), Memory(tmp_path / "m.db"),
                       SkillRegistry(ROOT / "phedev/skills/library"),
                       PromptLibrary(ROOT / "prompts"), tmp_path / "backups")


def act(**kw):
    return json.dumps(kw)


@pytest.fixture
def api(tmp_path):
    with TestClient(create_app(Config(), FakeEngine(), tmp_path)) as client:
        yield client


def test_health_and_listing(api):
    assert api.get("/health").json()["status"] == "ok"
    assert api.get("/api/tags").json() == {"models": []}
    assert api.get("/v1/models").json()["object"] == "list"
    assert len(api.get("/api/skills").json()["skills"]) == 170
    assert api.get("/").status_code == 200


def test_chat_stream_and_session(api):
    body = {"messages": [{"role": "user", "content": "hi"}], "session_id": "s1"}
    r = api.post("/api/chat", json=body)
    assert '"mock "' in r.text and r.text.endswith("data: [DONE]\n\n")
    history = api.get("/api/memory?session=s1").json()["history"]
    assert [h["content"] for h in history] == ["hi", "mock stream"]
    r = api.post("/v1/chat/completions", json=body | {"stream": False})
    assert r.json()["choices"][0]["message"]["content"] == "mock reply"


def test_api_key_origin_and_host(tmp_path):
    with TestClient(create_app(Config(api_key="k" * 16), FakeEngine(), tmp_path)) as c:
        assert c.get("/api/tags").status_code == 401
        assert c.get("/api/tags", headers={"x-api-key": "k" * 16}).status_code == 200
        assert c.get("/health").status_code == 200
    with TestClient(create_app(Config(), FakeEngine(), tmp_path)) as c:
        assert c.get("/api/tags", headers={"origin": "http://evil.example"}).status_code == 403
        assert c.get("/api/tags", headers={"host": "evil.example"}).status_code == 403


def test_workspace_sandbox_and_backup(tmp_path):
    root = tmp_path / "p"
    root.mkdir()
    (root / "a.txt").write_text("old")
    (root / ".env").write_text("X=1")
    ws = Workspace(root, tmp_path / "bk")
    for bad in ("../x", "/etc/passwd", ".env", ".git/config"):
        with pytest.raises(ToolError):
            ws.path(bad)
    backup = ws.write("a.txt", "new")
    assert Path(backup).read_text() == "old" and ws.read("a.txt") == "new"
    with pytest.raises(ToolError):
        ws.run("rm -rf /")


def test_api_workspace_is_confined(api):
    r = api.post("/api/agent/run", json={"task": "x", "workspace": "../.."})
    assert r.status_code == 400


def test_memory_persists_redacts_and_deletes(tmp_path):
    memory = Memory(tmp_path / "m.db")
    memory.add_note("decision", "use SQLite; password: hunter2 token=abc123")
    memory.close()
    memory = Memory(tmp_path / "m.db")
    content = memory.notes()[0]["content"]
    assert "hunter2" not in content and "abc123" not in content
    assert memory.search("sqlite")
    memory.wipe()
    assert not memory.notes()
    assert "sk-" + "a" * 20 not in redact("key sk-" + "a" * 20)


@pytest.mark.parametrize("task,expected", [
    ("fix UnsatisfiedLinkError in my JNI code", "jni-signatures"),
    ("my sqlite database is locked", "sqlite-usage"),
    ("resolve a merge conflict", "git-conflicts"),
])
def test_skill_routing(task, expected):
    registry = SkillRegistry(ROOT / "phedev/skills/library")
    assert expected in [s.name for s in registry.route(task)]


def test_agent_proposes_without_permission(tmp_path):
    (tmp_path / "w").mkdir()
    b = brain(tmp_path, [act(tool="write_file", path="x.py", content="a=1\n"),
                         act(tool="final", answer="done")])
    result = b.run("write code", str(tmp_path / "w"))
    assert result["status"] == "awaiting_approval" and not (tmp_path / "w/x.py").exists()
    b.approve(result["proposals"][0]["id"])
    assert (tmp_path / "w/x.py").read_text() == "a=1\n"


def test_patch_file_infers_unique_path(tmp_path):
    w = tmp_path / "w"
    w.mkdir()
    (w / "a.py").write_text("VALUE = 1\n")
    b = brain(tmp_path, [
        act(tool="patch_file", old="VALUE = 1", new="VALUE = 2"),
        act(tool="final", answer="done")])
    result = b.run("change value", str(w), allow_write=True)
    assert result["status"] == "finished"
    assert (w / "a.py").read_text() == "VALUE = 2\n"


def test_patch_file_accepts_path_alias(tmp_path):
    w = tmp_path / "w"
    w.mkdir()
    (w / "a.py").write_text("VALUE = 1\n")
    b = brain(tmp_path, [
        act(tool="patch_file", file="a.py", old="VALUE = 1", new="VALUE = 2"),
        act(tool="final", answer="done")])
    result = b.run("change value", str(w), allow_write=True)
    assert result["status"] == "finished"
    assert (w / "a.py").read_text() == "VALUE = 2\n"


def test_patch_file_ambiguous_without_path_fails_clearly(tmp_path):
    w = tmp_path / "w"
    w.mkdir()
    (w / "a.py").write_text("VALUE = 1\n")
    (w / "b.py").write_text("VALUE = 1\n")
    b = brain(tmp_path, [
        act(tool="patch_file", old="VALUE = 1", new="VALUE = 2")] * 3)
    result = b.run("change value", str(w), allow_write=True)
    assert result["status"] == "failed"
    obs = "\n".join(step["observation"] for step in result["steps"])
    assert "needs path" in obs and "a.py" in obs and "b.py" in obs
    assert (w / "a.py").read_text() == "VALUE = 1\n"


def test_agent_cannot_claim_verification(tmp_path):
    (tmp_path / "w").mkdir()
    b = brain(tmp_path, [act(tool="write_file", path="x.py", content="a=1\n"),
                         act(tool="final", answer="all tests pass")])
    assert b.run("code", str(tmp_path / "w"), allow_write=True)["verified"] is False


def test_agent_fix_then_verify_runs_real_pytest(tmp_path):
    w = tmp_path / "w"
    w.mkdir()
    (w / "test_add.py").write_text("from add import add\ndef test_a():\n    assert add(1,2)==3\n")
    b = brain(tmp_path, [
        act(tool="write_file", path="add.py", content="def add(a,b):\n    return a-b\n"),
        act(tool="run_tests", command="pytest"),
        act(tool="write_file", path="add.py", content="def add(a,b):\n    return a+b\n"),
        act(tool="run_tests", command="pytest"),
        act(tool="final", answer="fixed")])
    result = b.run("fix add", str(w), allow_write=True, allow_exec=True)
    assert result["verified"] is True and result["status"] == "finished"


def test_parse_action():
    assert parse_action('text {"tool": "final", "answer": "}"} x')["answer"] == "}"
    with pytest.raises(ValueError):
        parse_action("no json")


def test_models_route_and_pull_validation(tmp_path):
    (tmp_path / "coding").mkdir()
    (tmp_path / "coding/tiny-Q4_K_M.gguf").write_bytes(b"GGUF")
    manager = ModelManager(tmp_path)
    assert manager.route("code").quantization == "Q4_K_M"
    for bad in ("http://x/a.gguf", "https://x/a.exe", "file:///etc/passwd"):
        with pytest.raises(ModelError):
            manager.pull(bad)


def test_cli(capsys):
    assert main(["skills", "docker"]) == 0
    assert "ops-docker" in capsys.readouterr().out
    assert main(["analyze", "/nonexistent.apk"]) == 2
    with pytest.raises(SystemExit):
        main(["--help"])
