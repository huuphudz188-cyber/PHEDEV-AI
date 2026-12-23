"""Tests for the upgraded PHEDEV AI Agents CLI UI and live agent streaming."""
import io
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from phedev.agent.brain import PhedevBrain, PromptLibrary
from phedev.cli import agent_ui, theme, views, widgets
from phedev.cli.main import main
from phedev.cli.markdown import StreamMarkdownRenderer, render_markdown
from phedev.config import Config
from phedev.memory.store import Memory
from phedev.server.app import create_app
from phedev.skills.router import SkillRegistry
from test_mock import FakeEngine, act

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def reset_color_mode():
    theme.set_color_mode(None)
    yield
    theme.set_color_mode(None)


def test_theme_vietnamese_width_and_wrapping():
    text = "Nâng cấp project AI thành AI Agents CLI siêu đẹp!"
    assert theme.visible_len(text) == len(text)
    theme.set_color_mode(True)
    styled = theme.gold(text, bold=True)
    assert theme.strip_ansi(styled) == text
    assert theme.visible_len(styled) == len(text)
    wrapped = theme.wrap_ansi(styled, 20)
    assert len(wrapped) >= 3
    assert all(theme.visible_len(line) <= 20 for line in wrapped)
    assert theme.visible_len(theme.truncate_ansi(styled, 15)) <= 15


def test_widgets_render_cleanly():
    theme.set_color_mode(True)
    b = widgets.banner(version="3.0.0", server_online=True, model="Qwen3.5-0.8B-Q8_0",
                       skills_count=170, mode="agent", workspace=".", allow_write=False,
                       allow_exec=False, ram_free_gb=6.4, gpu="RTX 4060")
    assert "PHEDEV" in theme.strip_ansi(b)
    assert "ONLINE" in theme.strip_ansi(b)
    # Verify every bordered line in the session card has exact equal visible width
    card_lines = [ln for ln in theme.strip_ansi(b).splitlines() if ln.startswith(("╭", "│", "╰"))]
    assert len({len(ln) for ln in card_lines}) == 1

    cb = widgets.banner(version="3.0.0", compact=True)
    assert "PHEDEV AI VIP 3.0.0" in theme.strip_ansi(cb)

    t = widgets.table(["SKILL", "DESC"], [["ops-docker", "Container tips"]], title="TEST")
    assert "ops-docker" in theme.strip_ansi(t)

    d = widgets.diff_view("--- a/x.py\n+++ b/x.py\n@@ -1,1 +1,2 @@\n-a = 1\n+a = 2\n+b = 3\n",
                          title="x.py")
    plain = theme.strip_ansi(d)
    assert "+2" in plain and "-1" in plain and "a = 2" in plain

    tr = widgets.tree("demo", ["src/app.py", "src/utils.py", "README.md"])
    assert "app.py" in theme.strip_ansi(tr) and "README.md" in theme.strip_ansi(tr)

    g = widgets.gauge("RAM", 4.2, 16.0)
    assert "26%" in theme.strip_ansi(g)

    pb = widgets.progress_bar(50 * 1024 * 1024, 100 * 1024 * 1024, 5.0)
    assert "50.0%" in theme.strip_ansi(pb)


def test_markdown_and_streaming_renderer():
    theme.set_color_mode(True)
    sample = (
        "# Heading One\n"
        "## Heading Two\n"
        "Text with **bold**, *italic*, and `inline()`.\n"
        "- item one\n"
        "> quoted line\n"
        "```python\n"
        "def hello(name: str) -> str:\n"
        "    return f'hi {name}'\n"
        "```\n"
    )
    rendered = render_markdown(sample)
    plain = theme.strip_ansi(rendered)
    assert "Heading One" in plain
    assert "python" in plain
    assert "def hello" in plain

    buf = io.StringIO()
    streamer = StreamMarkdownRenderer(stream=buf, indent="  ")
    for i in range(0, len(sample), 7):
        streamer.feed(sample[i:i + 7])
    streamer.finish()
    s_plain = theme.strip_ansi(buf.getvalue())
    assert "Heading One" in s_plain and "def hello" in s_plain


def test_agent_events_and_reject(tmp_path):
    w = tmp_path / "w"
    w.mkdir()
    events = []
    b = PhedevBrain(
        FakeEngine([
            act(tool="list_files"),
            act(tool="write_file", path="hello.py", content="print('hi')\n"),
            act(tool="final", answer="Proposed hello.py"),
        ]),
        Memory(tmp_path / "m.db"),
        SkillRegistry(ROOT / "phedev/skills/library"),
        PromptLibrary(ROOT / "prompts"),
        tmp_path / "backups",
    )
    result = b.run("write hello script", str(w), on_event=events.append)
    types = [e["type"] for e in events]
    assert types[0] == "start"
    assert "thinking" in types
    assert "action" in types
    assert "proposal" in types
    assert "observation" in types
    assert types[-1] == "done"
    assert result["status"] == "awaiting_approval"

    prop_id = result["proposals"][0]["id"]
    assert b.reject(prop_id) == {"rejected": "hello.py"}
    assert prop_id not in b.pending


def test_agent_stream_and_reject_endpoints(tmp_path):
    engine = FakeEngine([
        act(tool="write_file", path="a.py", content="x = 1\n"),
        act(tool="final", answer="Done"),
    ])
    with TestClient(create_app(Config(), engine, tmp_path)) as c:
        resp = c.post("/api/agent/stream", json={"task": "create a.py", "workspace": "."})
        assert resp.status_code == 200
        assert "text/event-stream" in resp.headers["content-type"]
        frames = [
            json.loads(line[6:])
            for line in resp.text.splitlines()
            if line.startswith("data: ") and line != "data: [DONE]"
        ]
        event_types = [f["type"] for f in frames]
        assert "start" in event_types
        assert "proposal" in event_types
        assert event_types[-1] == "done"
        assert resp.text.endswith("data: [DONE]\n\n")

        prop_id = next(f["proposal"]["id"] for f in frames if f["type"] == "proposal")
        rej = c.post("/api/agent/reject", json={"id": prop_id})
        assert rej.status_code == 200 and rej.json()["rejected"] == "a.py"


def test_agent_timeline_renders_all_events():
    theme.set_color_mode(True)
    buf = io.StringIO()
    tl = agent_ui.AgentTimeline(stream=buf)
    tl.handle({"type": "start", "task": "fix bug", "intent": "debug", "model": "qwen",
               "skills": ["py-pytest"], "workspace": ".", "max_steps": 6,
               "allow_write": True, "allow_exec": True})
    tl.handle({"type": "thinking", "step": 1, "max_steps": 6})
    tl.handle({"type": "action", "step": 1, "tool": "write_file",
               "args": {"path": "app.py", "content": "<10 chars, 1 lines>"}})
    tl.handle({"type": "file_written", "step": 1, "path": "app.py",
               "diff": "--- a/app.py\n+++ b/app.py\n@@ -1,1 +1,1 @@\n-old\n+new\n"})
    tl.handle({"type": "observation", "step": 1, "tool": "write_file",
               "ok": True, "elapsed_ms": 120, "observation": "written"})
    tl.handle({"type": "verified", "step": 2, "command": "pytest", "exit_code": 0, "verified": True})
    tl.handle({"type": "done", "result": {
        "status": "finished", "verified": True, "changed_files": ["app.py"],
        "proposals": [], "steps": [{}, {}], "elapsed_ms": 340,
        "answer": "Fixed **bug** in `app.py`.",
    }})
    out = theme.strip_ansi(buf.getvalue())
    assert "AGENT RUN" in out
    assert "py-pytest" in out
    assert "PASS" in out
    assert "VERIFIED" in out
    assert "Fixed bug in app.py" in out or "app.py" in out


def test_cli_new_views_and_flags(capsys):
    assert main(["--color", "skills", "docker"]) == 0
    out = theme.strip_ansi(capsys.readouterr().out)
    assert "ops-docker" in out

    assert main(["--color", "skills", "--inspect", "ops-docker"]) == 0
    assert "ops-docker" in theme.strip_ansi(capsys.readouterr().out)

    assert main(["models"]) == 0
    assert main(["config"]) == 0
    assert main(["doctor"]) in (0, 1)
    assert "PHEDEV DOCTOR" in theme.strip_ansi(capsys.readouterr().out)
