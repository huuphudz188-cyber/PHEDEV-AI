
"""
PhedevBrain
Intent -> directory reading -> stack detection -> skills
-> compact context -> tool loop -> verification.

Project discovery uses read_directory exclusively.
No Workspace class or inspect_workspace dependency.
"""

from __future__ import annotations

import fnmatch
import json
import os
import re
import time
import uuid

from collections.abc import Callable
from pathlib import Path

from phedev.engine import hardware
from phedev.memory.store import Memory, redact
from phedev.prompts.optimizer import PromptEvolver, optimize_prompt
from phedev.search import fold_vietnamese
from phedev.skills.router import SkillRegistry
from phedev.tools import smart_tools
from phedev.tools.workspace import (
    COMMANDS,
    VERIFY_COMMANDS,
    ProjectTools,
    ToolError,
)


INTENTS: dict[str, tuple[str, ...]] = {
    "android": (
        r"\b(apk|aab|android|smali|baksmali|jadx|manifest|dex|jni|ndk|gradle|agp|logcat|compose)\b",
    ),
    "security": (
        r"\b(security|audit|vuln|vulnerability|xss|sqli|csrf|injection|traversal|cve|secret|exploit|authz|bypass)\b",
        r"bao mat|lo hong|kiem tra bao mat|tan cong|ma doc",
    ),
    "performance": (
        r"\b(perf|performance|slow|optimi[sz]e|latency|p99|profil|benchmark|throughput|jank|fps|ram|memory leak|tok/s)\b",
        r"hieu nang|toi uu|cham|tang toc|bo nho",
    ),
    "debug": (
        r"\b(bug|error|crash|fix|traceback|exception|fail|failed|failing|segfault|npe|anr|flaky|hang|timeout|locked)\b",
        r"loi|sua|khac phuc|treo|sap|khong chay",
    ),
    "build": (
        r"\b(build|compile|bundle|package|wheel|cmake|linker|cargo|mypy|ruff|tsc|lint)\b",
        r"bien dich|dong goi|xay dung|kiem tra kieu",
    ),
    "architecture": (
        r"\b(architecture|design|refactor|module|boundary|scalab|migration|pattern)\b",
        r"kien truc|thiet ke|tai cau truc|mo dun",
    ),
    "analyze": (
        r"\b(analy[sz]e|review|audit|explain|inspect|trace|summary|understand|how does)\b",
        r"phan tich|kiem tra|giai thich|danh gia|doc hieu",
    ),
    "test": (
        r"\b(pytest|unittest|unit test|integration test|fuzz|coverage|mock|assert)\b",
        r"kiem thu|viet test|chay test",
    ),
    "code": (
        r"\b(code|implement|function|class|method|endpoint|api|script|feature|add|create|write)\b",
        r"viet|lap trinh|tao|them chuc nang|trien khai",
    ),
}

PROMPT_FOR = {
    "android": "android_reverse",
    "security": "security_audit",
    "performance": "performance",
    "debug": "debugging",
    "build": "debugging",
    "architecture": "architecture",
    "analyze": "deep_analysis",
    "test": "coding",
    "code": "coding",
    "chat": "coding",
}

ACTION_SCHEMA = {
    "type": "object",
    "properties": {
        "thought": {"type": "string"},
        "tool": {
            "type": "string",
            "enum": [
                "list_files",
                "find_files",
                "find_symbols",
                "read_file",
                "read_range",
                "read_all",
                "read_directory",
                "search",
                "project_outline",
                "analyze_code",
                "import_graph",
                "git_status",
                "calc",
                "improve_prompt",
                "patch_file",
                "write_file",
                "run_tests",
                "final",
            ],
        },
        "path": {"type": "string"},
        "file": {"type": "string"},
        "file_path": {"type": "string"},
        "filepath": {"type": "string"},
        "filePath": {"type": "string"},
        "target": {"type": "string"},
        "target_file": {"type": "string"},
        "filename": {"type": "string"},
        "content": {"type": "string"},
        "old": {"type": "string"},
        "new": {"type": "string"},
        "query": {"type": "string"},
        "glob": {"type": "string"},
        "regex": {"type": "boolean"},
        "start_line": {"type": "integer"},
        "end_line": {"type": "integer"},
        "limit": {"type": "integer"},
        "command": {"type": "string"},
        "answer": {"type": "string"},
    },
    "required": ["tool"],
}

_THINK_TAG_RE = re.compile(
    r"<think>.*?</think>",
    re.IGNORECASE | re.DOTALL,
)

_TRAILING_COMMA_RE = re.compile(r",\s*([}\]])")

_PATH_ALIASES = (
    "path",
    "file",
    "file_path",
    "filepath",
    "filePath",
    "target",
    "target_file",
    "filename",
)

_PLACEHOLDER_PATHS = {
    "path/to/your/file",
    "path/to/your/project",
    "your/file",
    "your/project",
    "replace/with/path",
    "file/path",
}

IGNORED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".idea",
    ".gradle",
    "build",
    "dist",
    "target",
    ".next",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
}

MAX_FILE_SIZE = 1024 * 1024
MAX_PROJECT_BYTES = 12 * 1024 * 1024


def detect_intents(text: str) -> list[tuple[str, int]]:
    folded = fold_vietnamese(text)
    scored = []

    for intent, patterns in INTENTS.items():
        hits = sum(
            len(re.findall(pattern, folded))
            for pattern in patterns
        )

        if hits:
            scored.append((intent, hits))

    scored.sort(key=lambda item: -item[1])
    return scored


def detect_intent(text: str) -> str:
    ranked = detect_intents(text)
    return ranked[0][0] if ranked else "chat"


def _strip_reasoning(text: str) -> str:
    cleaned = _THINK_TAG_RE.sub("", text)

    if "<think>" in cleaned.lower():
        before = re.split(
            r"<think>",
            cleaned,
            maxsplit=1,
            flags=re.IGNORECASE,
        )[0]

        if "{" in before:
            cleaned = before

    return cleaned


def parse_action(text: str) -> dict:
    """Parse and normalize flat or nested agent actions."""
    if not isinstance(text, str):
        raise ValueError("Model response must be a string")

    cleaned = _strip_reasoning(text)
    decoder = json.JSONDecoder()
    candidates = [cleaned]

    if cleaned != text:
        candidates.append(text)

    for source_text in candidates:
        for match in re.finditer(r"\{", source_text):
            chunk = source_text[match.start():]

            try:
                value, _ = decoder.raw_decode(chunk)
            except json.JSONDecodeError:
                repaired = _TRAILING_COMMA_RE.sub(r"\\1", chunk)
                try:
                    value, _ = decoder.raw_decode(repaired)
                except json.JSONDecodeError:
                    continue

            if not isinstance(value, dict):
                continue

            # Support {"tool": "...", "arguments": {...}}
            action = dict(value)
            nested = action.get("arguments")

            if isinstance(nested, dict):
                for key, item in nested.items():
                    if key not in action or action[key] in (None, ""):
                        action[key] = item

            # Support {"tool": "...", "parameters": {...}}
            nested = action.get("parameters")

            if isinstance(nested, dict):
                for key, item in nested.items():
                    if key not in action or action[key] in (None, ""):
                        action[key] = item

            tool = action.get("tool")

            if not isinstance(tool, str) or not tool.strip():
                continue

            action["tool"] = tool.strip()
            return action

    raise ValueError("no JSON action object found")


class PromptLibrary:

    def __init__(self, root: Path):
        self.root = Path(root)

    def get(self, name: str) -> str:
        path = self.root / f"{name}.md"

        if not path.is_file():
            return ""

        try:
            return path.read_text(
                encoding="utf-8"
            ).strip()
        except OSError:
            return ""


def _action_path(action: dict) -> str:
    for key in _PATH_ALIASES:
        value = action.get(key)

        if isinstance(value, str) and value.strip():
            return value.strip()

    return ""


def _is_placeholder_path(path: str) -> bool:
    cleaned = (
        (path or "")
        .strip()
        .replace("\\", "/")
        .strip("/")
        .lower()
    )

    if not cleaned:
        return True

    if cleaned in _PLACEHOLDER_PATHS:
        return True

    parts = cleaned.split("/")

    return any(
        part in {
            "your_project",
            "your-project",
            "your_file",
            "your-file",
        }
        for part in parts
    )


def read_directory(
    directory: str | Path,
    limit: int = 500,
    glob: str = "",
) -> dict:
    """
    Recursively read a project directory.

    This is the project discovery function.
    It returns file paths and readable text contents.
    """

    root = Path(directory).expanduser().resolve()

    if not root.exists():
        raise ToolError(f"Directory does not exist: {root}")

    if not root.is_dir():
        raise ToolError(f"Not a directory: {root}")

    limit = max(1, min(int(limit), 5000))

    files = []
    errors = []
    total_bytes = 0
    truncated = False

    for current, dirs, names in os.walk(
        root,
        followlinks=False,
    ):
        dirs[:] = sorted(
            d for d in dirs
            if d not in IGNORED_DIRS
            and not (Path(current) / d).is_symlink()
        )

        for name in sorted(names):
            file_path = Path(current) / name

            try:
                if file_path.is_symlink():
                    continue

                if not file_path.is_file():
                    continue

                relative = file_path.relative_to(root).as_posix()

                if glob and not fnmatch.fnmatch(relative, glob):
                    continue

                stat = file_path.stat()

                if stat.st_size > MAX_FILE_SIZE:
                    continue

                if total_bytes + stat.st_size > MAX_PROJECT_BYTES:
                    truncated = True
                    break

                content = file_path.read_text(
                    encoding="utf-8",
                    errors="replace",
                )

                total_bytes += stat.st_size

                files.append({
                    "path": relative,
                    "content": content,
                    "lines": len(content.splitlines()),
                    "size": stat.st_size,
                })

                if len(files) >= limit:
                    truncated = True
                    break

            except (OSError, ValueError) as exc:
                errors.append({
                    "file": str(file_path),
                    "error": str(exc),
                })

        if truncated:
            break

    return {
        "root": str(root),
        "file_count": len(files),
        "total_bytes": total_bytes,
        "truncated": truncated,
        "files": files,
        "errors": errors[:30],
    }


def _format_stack_hint(stack: dict) -> str:
    languages = ", ".join(
        stack.get("languages", [])
    ) or "unknown"

    manifests = ", ".join(
        stack.get("manifests", [])
    ) or "none"

    tests = ", ".join(
        stack.get("available_tests", [])
        or stack.get("suggested_tests", [])
    ) or "none"

    checks = ", ".join(
        stack.get("available_checks", [])
        or stack.get("suggested_checks", [])
    ) or "none"

    return "\n".join([
        f"Languages: {languages}",
        f"Manifests: {manifests}",
        f"Files: {stack.get('file_count', 0)}",
        f"Tests: {tests}",
        f"Checks: {checks}",
        f"Recommended: {stack.get('recommended', 'none')}",
    ])


class PhedevBrain:

    def __init__(
        self,
        engine,
        memory: Memory,
        skills: SkillRegistry,
        prompts: PromptLibrary,
        backups: Path,
        max_steps: int = 12,
        exec_timeout: int = 120,
        evolver: PromptEvolver | None = None,
    ):
        self.engine = engine
        self.memory = memory
        self.skills = skills
        self.prompts = prompts

        self.backups = Path(backups)
        self.max_steps = max(1, int(max_steps))
        self.exec_timeout = max(1, int(exec_timeout))

        self.evolver = evolver or PromptEvolver(
            memory,
            engine,
        )

        self.pending: dict[str, dict] = {}

    def _make_tools(self, root: str | Path) -> ProjectTools:
        """
        Create the new project tool interface.
        No Workspace compatibility layer is used.
        """
        path = Path(root).expanduser().resolve()

        if not path.exists():
            raise ToolError(f"Project does not exist: {path}")

        if not path.is_dir():
            raise ToolError(f"Project is not a directory: {path}")

        return ProjectTools(path)

    def _build_plan(
        self,
        task: str,
        intent: str,
        stack: dict,
        skills: list[str],
        project: dict,
    ) -> dict:
        hints = []

        tokens = re.findall(
            r"[A-Za-z0-9_./-]{4,}",
            task,
        )

        for token in tokens[:5]:
            for item in project["files"]:
                if (
                    token.lower() in item["path"].lower()
                    and item["path"] not in hints
                ):
                    hints.append(item["path"])

        entry_names = {
            "main.py",
            "app.py",
            "server.py",
            "__main__.py",
            "index.js",
            "index.ts",
            "main.go",
            "main.rs",
            "index.html",
            "pyproject.toml",
            "package.json",
            "requirements.txt",
            "cargo.toml",
            "go.mod",
            "build.gradle",
        }

        for item in project["files"]:
            relative = item["path"]

            if (
                Path(relative).name.lower() in entry_names
                and relative not in hints
            ):
                hints.append(relative)

            if len(hints) >= 10:
                break

        recommended = stack.get("recommended", "")

        steps = [
            "Read project directory and identify real source files.",
            "Analyze relevant code and dependencies.",
            "Plan minimal changes.",
        ]

        if recommended:
            steps.append(f"Verify with {recommended}")

        steps.append("Summarize changes and verification status.")

        return {
            "intent": intent,
            "skills": skills,
            "candidate_files": hints[:10],
            "recommended_check": recommended,
            "steps": steps,
        }

    def _compress_messages(
        self,
        messages: list[dict],
        max_msgs: int = 18,
    ) -> list[dict]:
        if len(messages) <= max_msgs:
            return messages

        head = messages[:2]
        tail = messages[-10:]
        middle = messages[2:-10]

        bullets = []

        for message in middle:
            content = str(
                message.get("content", "")
            ).replace("\n", " ").strip()

            if message.get("role") == "assistant":
                bullets.append(f"- action: {content[:120]}")

            elif content.startswith("Observation:"):
                bullets.append(f"- result: {content[12:][:140]}")

        summary = (
            "Earlier steps summary:\n"
            + "\n".join(bullets[-14:])
        )

        return head + [
            {
                "role": "user",
                "content": summary,
            }
        ] + tail

    def _auto_lab_scan(
        self,
        project: dict,
        plan: dict,
    ) -> dict:
        all_files = project.get("files", [])

        if not all_files:
            return {
                "file_count": 0,
                "files": [],
                "analyzed": [],
                "issues": [],
                "summary": "Empty project.",
            }

        code_exts = {
            ".py", ".js", ".ts", ".tsx", ".jsx",
            ".rs", ".go", ".java", ".kt",
            ".php", ".c", ".cpp", ".h", ".hpp",
        }

        targets = []

        for relative in plan.get("candidate_files", []):
            if (
                Path(relative).suffix.lower() in code_exts
                and relative not in targets
            ):
                targets.append(relative)

        for item in all_files:
            relative = item["path"]

            if len(targets) >= 3:
                break

            if (
                Path(relative).suffix.lower() in code_exts
                and "test" not in relative.lower()
                and relative not in targets
            ):
                targets.append(relative)

        analyzed = []

        for relative in targets[:3]:
            try:
                content = next(
                    item["content"]
                    for item in all_files
                    if item["path"] == relative
                )

                analyzed.append({
                    "path": relative,
                    "lines": len(content.splitlines()),
                    "functions": [],
                    "classes": [],
                    "issue_count": 0,
                })

            except StopIteration:
                continue

        return {
            "file_count": len(all_files),
            "files": [
                item["path"]
                for item in all_files[:30]
            ],
            "analyzed": analyzed,
            "issues": [],
            "summary": (
                f"{len(all_files)} files, "
                f"{len(analyzed)} source files selected."
            ),
        }

    def context(
        self,
        task: str,
        intent: str,
        tools: ProjectTools,
        plan: dict | None = None,
        lab: dict | None = None,
        project: dict | None = None,
    ) -> tuple[str, list[str]]:
        chosen = self.skills.route(task, limit=3)
        stack = tools.detect_stack()

        profile_name = f"agent:{intent}"
        base_prompt = self.prompts.get("autonomous_agent")

        active_profile = self.memory.get_active_prompt(
            profile_name
        )

        parts = [
            (
                active_profile["content"]
                if active_profile
                else base_prompt
            ),
            self.prompts.get(
                PROMPT_FOR.get(intent, "coding")
            ),
        ]

        lessons = self.evolver.get_lessons_for(
            profile_name,
            limit=4,
        )

        if lessons:
            parts.append(
                "## Learned lessons\n"
                + "\n".join(f"- {lesson}" for lesson in lessons)
            )

        if plan:
            parts.append(
                "## Pre-flight plan\n"
                + json.dumps(
                    plan,
                    ensure_ascii=False,
                    indent=2,
                )
            )

        if lab:
            parts.append(
                "## Project analysis\n"
                + json.dumps(
                    lab,
                    ensure_ascii=False,
                    indent=2,
                )[:5000]
            )

        for skill in chosen:
            body = (
                skill.compact_body(650)
                if hasattr(skill, "compact_body")
                else skill.body()[:650]
            )

            parts.append(f"## Skill: {skill.name}\n{body}")

        notes = self.memory.search(
            task,
            4,
            str(tools.root),
        )

        if notes:
            parts.append(
                "## Stored notes\n"
                + "\n".join(
                    "- " + note["content"][:280]
                    for note in notes
                )
            )

        parts.append(
            "## Detected project stack\n"
            + _format_stack_hint(stack)
        )

        project_files = (
            project.get("files", [])
            if project
            else []
        )

        file_list = [
            item["path"]
            for item in project_files
        ]

        files_body = "\n".join(
            f"[FILE] {path}"
            for path in file_list
        )

        if not files_body:
            files_body = "(No files returned by read_directory.)"

        parts.append(
            "## REAL PROJECT DIRECTORY\n"
            f"Project root: {tools.root}\n"
            f"File count: {len(file_list)}\n"
            f"{files_body}\n"
        )

        available_commands = (
            stack.get("available_tests", [])
            + stack.get("available_checks", [])
        )

        cmd_list = (
            ", ".join(dict.fromkeys(available_commands))
            if available_commands
            else ", ".join(COMMANDS)
        )

        parts.append(
            "## Action Format\n"
            "Return exactly ONE JSON action object.\n\n"
            "Project reading:\n"
            "- read_directory(path, limit?, glob?)\n"
            "- read_file(path)\n"
            "- read_range(path, start_line, end_line)\n"
            "- read_all(path, limit?, glob?)\n"
            "- list_files\n"
            "- find_files(query)\n"
            "- search(query, glob?, regex?)\n\n"
            "Analysis:\n"
            "- project_outline\n"
            "- analyze_code(path)\n"
            "- import_graph(path)\n"
            "- git_status\n"
            "- find_symbols(query, glob?)\n"
            "- calc(query)\n"
            "- improve_prompt(content, query?)\n\n"
            "Editing:\n"
            "- patch_file(path, old, new)\n"
            "- write_file(path, content)\n\n"
            f"Verification:\n- run_tests(command)\n"
            f"Allowed commands: {cmd_list}\n\n"
            "Final:\n- final(answer)\n\n"
            "IMPORTANT:\n"
            "1. Never call inspect_workspace.\n"
            "2. Always use read_directory for project discovery.\n"
            "3. Use real paths returned by read_directory.\n"
            "4. Never invent source code or file contents.\n"
            "5. Never claim tests passed without actual execution.\n"
            "6. Never write files without permission.\n"
            "7. Prefer patch_file over rewriting whole files.\n"
        )

        return (
            "\n\n".join(part for part in parts if part),
            [skill.name for skill in chosen],
        )

    def _apply_edit(
        self,
        path: str,
        content: str,
        allow_write: bool,
        tools: ProjectTools,
        changed: list[str],
        proposals: list[dict],
        step_num: int,
        emit: Callable[[dict], None],
    ) -> str:
        diff = tools.diff(path, content)

        if allow_write:
            tools.write(path, content)
            changed.append(path)

            self.memory.audit(
                "write_file",
                str(tools.path(path)),
            )

            emit({
                "type": "file_written",
                "step": step_num,
                "path": path,
                "diff": diff,
            })

            return "written"

        token = uuid.uuid4().hex

        proposal = {
            "id": token,
            "path": path,
            "diff": diff,
        }

        self.pending[token] = {
            "workspace": str(tools.root),
            "path": path,
            "content": content,
            "diff": diff,
        }

        proposals.append(proposal)

        emit({
            "type": "proposal",
            "step": step_num,
            "proposal": proposal,
        })

        return (
            "Saved as a proposal awaiting approval. "
            "NOT written."
        )

    def run(
        self,
        task: str,
        workspace_path: str,
        allow_write: bool = False,
        allow_exec: bool = False,
        model: str | None = None,
        on_event: Callable[[dict], None] | None = None,
    ) -> dict:
        def emit(event: dict) -> None:
            if on_event:
                on_event(event)

        started = time.monotonic()

        tools = self._make_tools(workspace_path)
        root = Path(tools.root).resolve()

        # Initial project discovery.
        project = read_directory(
            root,
            limit=5000,
        )

        intent = detect_intent(task)

        manager = getattr(self.engine, "models", None)

        if (
            not model
            and manager
            and not self.engine.cfg.default_model
        ):
            model = manager.route(
                intent,
                hardware.total_and_free_ram()[1],
            ).name

        stack = tools.detect_stack()
        stack["file_count"] = project["file_count"]

        skill_names = [
            skill.name
            for skill in self.skills.route(task, limit=3)
        ]

        plan = self._build_plan(
            task,
            intent,
            stack,
            skill_names,
            project,
        )

        lab = self._auto_lab_scan(project, plan)

        system, skills = self.context(
            task,
            intent,
            tools,
            plan=plan,
            lab=lab,
            project=project,
        )

        display_model = (
            model
            or getattr(
                getattr(self.engine, "cfg", None),
                "default_model",
                "",
            )
            or "auto"
        )

        emit({
            "type": "start",
            "task": task,
            "intent": intent,
            "model": display_model,
            "skills": skills,
            "workspace": str(root),
            "max_steps": self.max_steps,
            "allow_write": allow_write,
            "allow_exec": allow_exec,
        })

        emit({"type": "plan", "plan": plan})

        emit({
            "type": "directory",
            "file_count": project["file_count"],
            "truncated": project["truncated"],
        })

        emit({"type": "lab", "lab": lab})

        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": task},
        ]

        steps = []
        changed = []
        proposals = []

        verified = False
        answer = ""
        status = "step_limit"
        failures = 0

        last_sig = ""
        repeat_count = 0

        for number in range(1, self.max_steps + 1):
            emit({
                "type": "thinking",
                "step": number,
                "max_steps": self.max_steps,
            })

            step_t0 = time.monotonic()

            compact_msgs = self._compress_messages(messages)

            response = self.engine.chat(
                compact_msgs,
                model=model,
                temperature=0.1,
                response_format={
                    "type": "json_object",
                    "schema": ACTION_SCHEMA,
                },
            )

            reply = response["content"]

            messages.append({
                "role": "assistant",
                "content": reply,
            })

            ok = True

            try:
                action = parse_action(reply)
                tool = action["tool"]

                args = {
                    key: value
                    for key, value in action.items()
                    if key not in ("tool", "thought")
                }

                emit({
                    "type": "action",
                    "step": number,
                    "tool": tool,
                    "args": args,
                })

                sig = json.dumps(
                    {"tool": tool, "args": args},
                    sort_keys=True,
                    ensure_ascii=False,
                )

                repeat_count = (
                    repeat_count + 1
                    if sig == last_sig
                    else 0
                )

                last_sig = sig
                observation = ""

                if tool == "final":
                    answer = str(action.get("answer", ""))

                    if (
                        changed
                        and not verified
                        and allow_exec
                        and number < self.max_steps
                    ):
                        observation = (
                            "Files changed but no passing "
                            "verification command yet. "
                            "Run an authorized test command."
                        )
                    else:
                        status = "finished"

                        emit({
                            "type": "observation",
                            "step": number,
                            "tool": tool,
                            "ok": True,
                            "elapsed_ms": int(
                                (time.monotonic() - step_t0) * 1000
                            ),
                            "observation": "Final answer ready",
                        })

                        break

                elif tool == "read_directory":
                    requested = _action_path(action) or "."

                    directory = _resolve_dir(
                        tools,
                        requested,
                    )

                    absolute = (
                        root
                        if directory == "."
                        else tools.path(directory)
                    )

                    data = read_directory(
                        absolute,
                        limit=int(action.get("limit") or 500),
                        glob=str(action.get("glob", "")),
                    )

                    observation = redact(
                        json.dumps(
                            data,
                            ensure_ascii=False,
                            indent=2,
                        )
                    )

                elif tool == "list_files":
                    observation = "\n".join(
                        item["path"]
                        for item in project["files"]
                    ) or "No files found."

                elif tool == "read_file":
                    path = _resolve_path(
                        tools,
                        _action_path(action),
                    )

                    content = redact(tools.read(path))

                    observation = (
                        content[:5800] + "\n[truncated; use read_range]"
                        if len(content) > 6000
                        else content
                    )

                elif tool == "read_range":
                    path = _resolve_path(
                        tools,
                        _action_path(action),
                    )

                    observation = redact(
                        tools.read_range(
                            path,
                            int(action.get("start_line") or 1),
                            int(action.get("end_line") or 200),
                        )
                    )

                elif tool == "read_all":
                    path = _resolve_dir(
                        tools,
                        _action_path(action) or ".",
                    )

                    data = tools.read_all(
                        path,
                        limit=max(
                            1,
                            min(
                                int(action.get("limit") or 50),
                                500,
                            ),
                        ),
                        glob=str(action.get("glob", "")),
                    )

                    observation = redact(
                        json.dumps(
                            data,
                            ensure_ascii=False,
                            indent=2,
                        )
                    )

                elif tool == "find_files":
                    query = str(action.get("query", "")).strip()

                    if not query:
                        raise ToolError("find_files requires query")

                    hits = [
                        item["path"]
                        for item in project["files"]
                        if query.lower() in item["path"].lower()
                    ]

                    observation = "\n".join(hits) or "No matching files."

                elif tool == "find_symbols":
                    query = str(action.get("query", "")).strip()

                    if not query:
                        raise ToolError("find_symbols requires query")

                    hits = tools.find_symbols(
                        query,
                        glob=str(action.get("glob", "")),
                    )

                    observation = "\n".join(hits) or "No matching symbols."

                elif tool == "search":
                    query = str(action.get("query", "")).strip()

                    if not query:
                        raise ToolError("search requires query")

                    hits = tools.search(
                        query,
                        regex=bool(action.get("regex", False)),
                        glob=str(action.get("glob", "")),
                    )

                    observation = redact(
                        "\n".join(hits) or "No matches."
                    )

                elif tool == "project_outline":
                    outline = smart_tools.project_outline(tools)

                    observation = smart_tools.format_outline_text(
                        outline
                    )

                elif tool == "analyze_code":
                    path = _resolve_path(
                        tools,
                        _action_path(action),
                    )

                    info = smart_tools.analyze_code(tools, path)

                    observation = redact(
                        json.dumps(
                            info,
                            ensure_ascii=False,
                            indent=2,
                        )
                    )

                elif tool == "import_graph":
                    path = _resolve_path(
                        tools,
                        _action_path(action),
                    )

                    graph = smart_tools.import_graph(tools, path)

                    observation = json.dumps(
                        graph,
                        ensure_ascii=False,
                        indent=2,
                    )

                elif tool == "git_status":
                    observation = redact(
                        json.dumps(
                            smart_tools.git_status_summary(tools),
                            ensure_ascii=False,
                            indent=2,
                        )
                    )

                elif tool == "calc":
                    result = smart_tools.safe_calc(
                        str(
                            action.get(
                                "query",
                                action.get("content", ""),
                            )
                        )
                    )

                    observation = (
                        f"{result['expression']} = "
                        f"{result['result']}"
                    )

                elif tool == "improve_prompt":
                    optimized = optimize_prompt(
                        str(action.get("content", "")),
                        intent=intent,
                        mode=str(action.get("query", "auto")),
                        skills=skills,
                        use_llm=False,
                    )

                    observation = (
                        f"Score: {optimized['before']['score']} -> "
                        f"{optimized['after']['score']}\n"
                        f"{optimized['optimized']}"
                    )

                elif tool == "patch_file":
                    old = action.get("old")
                    new = action.get("new")

                    if (
                        not isinstance(old, str)
                        or not isinstance(new, str)
                        or not old.strip()
                    ):
                        raise ToolError(
                            "patch_file requires path, old and new"
                        )

                    path = _resolve_path(
                        tools,
                        _action_path(action),
                    )

                    updated, _ = tools.prepare_patch(
                        path,
                        old,
                        new,
                    )

                    verified = False

                    observation = self._apply_edit(
                        path,
                        updated,
                        allow_write,
                        tools,
                        changed,
                        proposals,
                        number,
                        emit,
                    )

                elif tool == "write_file":
                    path = _action_path(action)
                    content = action.get("content")

                    if (
                        not path
                        or _is_placeholder_path(path)
                        or not isinstance(content, str)
                    ):
                        raise ToolError(
                            "write_file requires a real path "
                            "and string content"
                        )

                    candidate = tools.path(path)

                    if candidate.exists() and not candidate.is_file():
                        raise ToolError("Target path is not a file")

                    verified = False

                    observation = self._apply_edit(
                        path,
                        content,
                        allow_write,
                        tools,
                        changed,
                        proposals,
                        number,
                        emit,
                    )

                elif tool == "run_tests":
                    if not allow_exec:
                        raise ToolError("Execution was not authorized")

                    command = str(action.get("command", ""))

                    if command not in COMMANDS:
                        raise ToolError(
                            f"Command not allowed: {command}"
                        )

                    result = tools.run(
                        command,
                        self.exec_timeout,
                    )

                    self.memory.audit(
                        "run",
                        f"{command} exit={result['exit_code']}",
                    )

                    is_verify = command in VERIFY_COMMANDS

                    verified = (
                        result["exit_code"] == 0
                        and is_verify
                    )

                    observation = (
                        f"exit_code={result['exit_code']}\n"
                        f"{result['output']}"
                    )

                    emit({
                        "type": "verified",
                        "step": number,
                        "command": command,
                        "exit_code": result["exit_code"],
                        "verified": verified,
                    })

                else:
                    raise ToolError(f"Unknown tool: {tool}")

                if repeat_count == 1 and tool != "final":
                    observation += (
                        "\n[STOP REPEATING: use another tool "
                        "or provide final answer.]"
                    )

                elif repeat_count >= 2 and tool != "final":
                    status = "loop_stopped"
                    answer = (
                        f"Stopped at step {number}: "
                        f"repeated tool {tool} without progress."
                    )
                    break

                failures = 0

            except (
                ToolError,
                ValueError,
                OSError,
                TypeError,
            ) as exc:
                tool = "error"
                observation = f"ERROR: {exc}"
                ok = False
                failures += 1

            elapsed_ms = int(
                (time.monotonic() - step_t0) * 1000
            )

            steps.append({
                "step": number,
                "tool": tool,
                "observation": observation[:1500],
            })

            emit({
                "type": "observation",
                "step": number,
                "tool": tool,
                "ok": ok,
                "elapsed_ms": elapsed_ms,
                "observation": observation[:1500],
            })

            if failures >= 3:
                status = "failed"
                break

            messages.append({
                "role": "user",
                "content": "Observation:\n" + observation[:6000],
            })

        if proposals and status == "finished":
            status = "awaiting_approval"

        learning = self.evolver.record_run_outcome(
            f"agent:{intent}",
            task=task,
            status=status,
            verified=verified and bool(changed),
            changed_files=changed,
            steps=steps,
            baseline_prompt=self.prompts.get("autonomous_agent"),
            intent=intent,
        )

        output = {
            "status": status,
            "intent": intent,
            "skills": skills,
            "answer": answer,
            "changed_files": sorted(set(changed)),
            "proposals": proposals,
            "verified": verified and bool(changed),
            "steps": steps,
            "plan": plan,
            "lab": lab,
            "learning": learning,
            "workspace": {
                "root": str(root),
                "files": [
                    item["path"]
                    for item in project["files"][:50]
                ],
            },
            "elapsed_ms": int(
                (time.monotonic() - started) * 1000
            ),
        }

        emit({
            "type": "done",
            "result": output,
        })

        return output

    def approve(self, token: str) -> dict:
        item = self.pending.get(token)

        if not item:
            raise ToolError(
                "Unknown or already used proposal id"
            )

        tools = self._make_tools(item["workspace"])

        if tools.diff(
            item["path"],
            item["content"],
        ) != item["diff"]:
            raise ToolError(
                "File changed since proposal. "
                "Run the agent again."
            )

        backup = tools.write(
            item["path"],
            item["content"],
        )

        del self.pending[token]

        self.memory.audit(
            "approve",
            str(tools.path(item["path"])),
        )

        return {
            "written": item["path"],
            "backup": backup,
            "verified": False,
        }

    def reject(self, token: str) -> dict:
        item = self.pending.pop(token, None)

        if not item:
            raise ToolError(
                "Unknown or already used proposal id"
            )

        self.memory.audit(
            "reject",
            item["path"],
        )

        return {
            "rejected": item["path"],
        }


def _resolve_path(
    tools: ProjectTools,
    path: str,
) -> str:
    cleaned = (path or "").strip()

    if not cleaned or _is_placeholder_path(cleaned):
        raise ToolError(
            "Missing real file path. Call read_directory first."
        )

    try:
        candidate = tools.path(cleaned)

        if candidate.is_file():
            return cleaned

    except (ToolError, OSError, ValueError):
        pass

    hits = tools.find_files(
        Path(cleaned).name,
        limit=10,
    )

    valid = []

    for hit in hits:
        try:
            if tools.path(hit).is_file() and hit not in valid:
                valid.append(hit)
        except (ToolError, OSError, ValueError):
            continue

    if len(valid) == 1:
        return valid[0]

    if len(valid) > 1:
        raise ToolError(
            f"Ambiguous path: {cleaned}. "
            f"Candidates: {', '.join(valid[:8])}"
        )

    raise ToolError(
        f"File not found: {cleaned}. "
        "Call read_directory and use a real project path."
    )


def _resolve_dir(
    tools: ProjectTools,
    path: str,
) -> str:
    cleaned = (path or "").strip()

    if _is_placeholder_path(cleaned):
        cleaned = ""

    if not cleaned:
        return "."

    try:
        candidate = tools.path(cleaned)

        if candidate.is_dir():
            return cleaned

    except (ToolError, OSError, ValueError):
        pass

    raise ToolError(f"Not a directory: {path}")
