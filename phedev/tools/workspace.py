"""
PHEDEV Project Tools
Standalone project file tools.

- No Workspace class.
- No data/workspace directory.
- Project root is explicitly supplied by the caller.
- Safe path validation.
- File scanning and reading.
- Smart search and symbol discovery.
- Stack detection.
- Surgical patching and backups.
- Controlled build/test runner.
"""

from __future__ import annotations

import difflib
import fnmatch
import os
import re
import shutil
import subprocess
import sys
import time
import tempfile

from pathlib import Path
from typing import Any

from phedev.search import fold_vietnamese


# ============================================================
# CONFIGURATION
# ============================================================

SKIP = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "env",
    "target",
    "build",
    "dist",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".phedev_backups",
    ".idea",
    ".gradle",
    ".next",
    ".turbo",
    "coverage",
}

SENSITIVE_SUFFIXES = (
    ".pem",
    ".key",
    ".jks",
    ".keystore",
    ".p12",
    ".pfx",
)

MAX_FILE = 400_000
MAX_FILES = 5000
MAX_READ_ALL = 300
MAX_SEARCH_RESULTS = 200
MAX_COMMAND_TIMEOUT = 120

SENSITIVE_NAMES = {
    ".env",
    ".env.local",
    ".env.production",
    "id_rsa",
    "id_ed25519",
    "credentials",
    ".netrc",
    ".git-credentials",
}

# Thư mục chứa khóa/thông tin đăng nhập: không bao giờ đọc.
SENSITIVE_DIRS = {".git", ".ssh", ".aws", ".gnupg"}

MAX_DIRS = 20000


def walk_inside_out(top: str | Path, skip: set[str] = SKIP):
    """Duyệt đệ quy, trả (thư_mục, tên_file): thư mục con sâu nhất trước, gốc sau cùng."""
    top = Path(top)
    collected: list[tuple[int, str, list[str]]] = []

    for base, dirs, names in os.walk(top, followlinks=False):
        dirs[:] = sorted(
            d for d in dirs
            if d not in skip and d not in SENSITIVE_DIRS
        )
        depth = len(Path(base).relative_to(top).parts)
        collected.append((depth, base, sorted(names)))

        if len(collected) >= MAX_DIRS:
            break

    collected.sort(key=lambda item: (-item[0], item[1]))

    for _, base, names in collected:
        yield Path(base), names


# ============================================================
# COMMAND ALLOWLIST
# ============================================================

COMMANDS: dict[str, list[str]] = {
    # Python
    "pytest": [
        sys.executable, "-m", "pytest", "-q"
    ],
    "unittest": [
        sys.executable, "-m", "unittest", "discover"
    ],
    "compile": [
        sys.executable, "-m", "compileall", "-q", "."
    ],
    "ruff": [
        sys.executable, "-m", "ruff", "check", "."
    ],
    "mypy": [
        sys.executable, "-m", "mypy", "."
    ],
    "pip-check": [
        sys.executable, "-m", "pip", "check"
    ],

    # JavaScript / TypeScript
    "npm-test": [
        "npm", "test"
    ],
    "npm-build": [
        "npm", "run", "build"
    ],
    "npm-lint": [
        "npm", "run", "lint"
    ],
    "npm-typecheck": [
        "npm", "run", "typecheck"
    ],
    "pnpm-test": [
        "pnpm", "test"
    ],
    "pnpm-build": [
        "pnpm", "run", "build"
    ],
    "tsc": [
        "npx", "--no-install", "tsc", "--noEmit"
    ],

    # Rust
    "cargo-test": [
        "cargo", "test"
    ],
    "cargo-check": [
        "cargo", "check"
    ],
    "cargo-build": [
        "cargo", "build"
    ],
    "cargo-clippy": [
        "cargo", "clippy", "--all-targets"
    ],

    # Go
    "go-test": [
        "go", "test", "./..."
    ],
    "go-build": [
        "go", "build", "./..."
    ],
    "go-vet": [
        "go", "vet", "./..."
    ],

    # Java / Kotlin / Android
    "gradle-test": [
        "gradle", "test"
    ],
    "gradle-build": [
        "gradle", "assembleDebug"
    ],
    "gradle-lint": [
        "gradle", "lint"
    ],
    "mvn-test": [
        "mvn", "test"
    ],
    "mvn-compile": [
        "mvn", "compile"
    ],

    # C / C++
    "cmake-build": [
        "cmake", "--build", "build"
    ],
    "ctest": [
        "ctest", "--test-dir", "build", "--output-on-failure"
    ],

    # .NET
    "dotnet-test": [
        "dotnet", "test"
    ],
    "dotnet-build": [
        "dotnet", "build"
    ],
}


VERIFY_COMMANDS = {
    "pytest",
    "unittest",
    "npm-test",
    "pnpm-test",
    "cargo-test",
    "go-test",
    "gradle-test",
    "mvn-test",
    "ctest",
    "dotnet-test",
}


# ============================================================
# SYMBOL PATTERNS
# ============================================================

_SYMBOL_PATTERNS: dict[str, tuple[re.Pattern, ...]] = {
    ".py": (
        re.compile(
            r"^\s*(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\("
        ),
        re.compile(
            r"^\s*class\s+([A-Za-z_]\w*)\b"
        ),
    ),

    ".js": (
        re.compile(
            r"^\s*(?:export\s+)?(?:async\s+)?function "
            r"([A-Za-z_$][\w$]*)\s*\("
        ),
        re.compile(
            r"^\s*(?:export\s+)?class "
            r"([A-Za-z_$][\w$]*)\b"
        ),
        re.compile(
            r"^\s*(?:export\s+)?(?:const|let|var) "
            r"([A-Za-z_$][\w$]*)\s*="
        ),
    ),

    ".ts": (
        re.compile(
            r"^\s*(?:export\s+)?(?:async\s+)?function "
            r"([A-Za-z_$][\w$]*)\s*[<(]"
        ),
        re.compile(
            r"^\s*(?:export\s+)?"
            r"(?:class|interface|type|enum) "
            r"([A-Za-z_$][\w$]*)\b"
        ),
    ),

    ".rs": (
        re.compile(
            r"^\s*(?:pub(?:\([^)]*\))?\s+)?"
            r"(?:async\s+)?fn\s+([A-Za-z_]\w*)"
        ),
        re.compile(
            r"^\s*(?:pub(?:\([^)]*\))?\s+)?"
            r"(?:struct|enum|trait|impl) "
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".go": (
        re.compile(
            r"^\s*func\s+(?:\([^)]*\)\s*)?"
            r"([A-Za-z_]\w*)\s*\("
        ),
        re.compile(
            r"^\s*type\s+([A-Za-z_]\w*)\s+"
            r"(?:struct|interface)\b"
        ),
    ),

    ".java": (
        re.compile(
            r"^\s*(?:(?:public|private|protected)\s+)?"
            r"(?:(?:static|final|abstract)\s+)*"
            r"(?:class|interface|enum|record)\s+"
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".kt": (
        re.compile(
            r"^\s*(?:suspend\s+)?"
            r"(?:fun|class|interface|object) "
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".php": (
        re.compile(
            r"^\s*(?:public|private|protected)?\s*"
            r"(?:static\s+)?function\s+([A-Za-z_]\w*)"
        ),
        re.compile(
            r"^\s*(?:abstract\s+|final\s+)?"
            r"(?:class|interface|trait)\s+"
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".c": (
        re.compile(
            r"^\s*(?:struct|enum|typedef)\s+"
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".cpp": (
        re.compile(
            r"^\s*(?:class|struct|namespace|enum)\s+"
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".h": (
        re.compile(
            r"^\s*(?:class|struct|namespace|enum)\s+"
            r"([A-Za-z_]\w*)"
        ),
    ),

    ".hpp": (
        re.compile(
            r"^\s*(?:class|struct|namespace|enum)\s+"
            r"([A-Za-z_]\w*)"
        ),
    ),
}

_SYMBOL_PATTERNS[".tsx"] = _SYMBOL_PATTERNS[".ts"]
_SYMBOL_PATTERNS[".jsx"] = _SYMBOL_PATTERNS[".js"]
_SYMBOL_PATTERNS[".mjs"] = _SYMBOL_PATTERNS[".js"]


_DEF_HINT_RE = re.compile(
    r"^\s*(?:export\s+|pub\s+|async\s+|"
    r"public\s+|private\s+|protected\s+)*"
    r"(?:def|class|function|fn|func|struct|"
    r"interface|enum|trait|type)\s+"
)


# ============================================================
# ERROR
# ============================================================

class ToolError(Exception):
    """Project tool error."""


# ============================================================
# PROJECT TOOLS
# ============================================================

class ProjectTools:

    def __init__(
        self,
        root: str | Path,
        backups: str | Path | None = None,
        read_anywhere: bool = False,
    ):
        self.root = Path(root).expanduser().resolve()
        # True: được ĐỌC ngoài root. Ghi/xóa luôn bị giới hạn trong root.
        self.read_anywhere = bool(read_anywhere)

        if not self.root.exists():
            raise ToolError(
                f"Project directory does not exist: {self.root}"
            )

        if not self.root.is_dir():
            raise ToolError(
                f"Project root is not a directory: {self.root}"
            )

        self.backups = (
            Path(backups).expanduser().resolve()
            if backups
            else self.root / ".phedev_backups"
        )

        self._scan_cache: list[str] | None = None
        self._scan_cache_time = 0.0

    # --------------------------------------------------------
    # ROOT
    # --------------------------------------------------------

    def refresh(self):
        self._scan_cache = None
        self._scan_cache_time = 0.0

    def path(
        self,
        relative: str | Path,
        must_exist: bool = False,
        write: bool = False,
    ) -> Path:

        raw = str(relative or ".").strip()

        if not raw:
            raw = "."

        candidate = Path(raw).expanduser()

        if candidate.is_absolute():
            target = candidate.resolve()
        else:
            target = (self.root / candidate).resolve()

        inside = target.is_relative_to(self.root)

        if not inside and (write or not self.read_anywhere):
            raise ToolError(
                f"Path is outside project root: {relative}"
            )

        parts = target.relative_to(self.root).parts if inside else target.parts

        if SENSITIVE_DIRS.intersection(parts):
            raise ToolError(
                "Access to Git/credential directories is disabled."
            )

        name = target.name.lower()

        if name in SENSITIVE_NAMES:
            raise ToolError(
                "Refusing to access a sensitive file."
            )

        if name.startswith(".env."):
            raise ToolError(
                "Refusing to access environment secret files."
            )

        if name.endswith(SENSITIVE_SUFFIXES):
            raise ToolError(
                "Refusing to access a sensitive file."
            )

        if must_exist and not target.exists():
            raise ToolError(
                f"File or directory does not exist: {relative}"
            )

        return target

    def relative(self, path: str | Path) -> str:
        target = Path(path).resolve()

        if target.is_relative_to(self.root):
            return target.relative_to(self.root).as_posix()

        if self.read_anywhere:
            return target.as_posix()

        raise ToolError(
            "Path is outside project root."
        )

    # --------------------------------------------------------
    # FILE INVENTORY
    # --------------------------------------------------------

    def files(
        self,
        limit: int = MAX_FILES,
        refresh: bool = False,
    ) -> list[str]:

        if (
            self._scan_cache is not None
            and not refresh
        ):
            return self._scan_cache[:limit]

        found: list[str] = []

        for current, names in walk_inside_out(self.root):

            for name in names:

                file_path = current / name

                try:
                    resolved = file_path.resolve()
                    resolved.relative_to(self.root)
                except (OSError, ValueError):
                    continue

                if not resolved.is_file():
                    continue

                if self._is_sensitive(resolved):
                    continue

                found.append(
                    self.relative(resolved)
                )

                if len(found) >= limit:
                    self._scan_cache = found
                    self._scan_cache_time = time.monotonic()
                    return found

        self._scan_cache = found
        self._scan_cache_time = time.monotonic()

        return found[:limit]

    @staticmethod
    def _is_sensitive(path: Path) -> bool:
        name = path.name.lower()

        return (
            name in SENSITIVE_NAMES
            or name.startswith(".env.")
            or name.endswith(SENSITIVE_SUFFIXES)
        )

    # --------------------------------------------------------
    # DIRECTORY READING
    # --------------------------------------------------------

    def read_directory(
        self,
        relative: str = ".",
        max_files: int = MAX_FILES,
        glob: str = "",
    ) -> dict[str, Any]:

        target = self.path(relative, must_exist=True)

        if not target.is_dir():
            raise ToolError(
                f"Not a directory: {relative}"
            )

        results = []
        total = 0

        for current, names in walk_inside_out(target):

            for name in names:

                file_path = current / name

                try:
                    resolved = file_path.resolve()
                    resolved.relative_to(target)  # chặn symlink trỏ ra ngoài
                except (OSError, ValueError):
                    continue

                if not resolved.is_file():
                    continue

                if self._is_sensitive(resolved):
                    continue

                rel = self.relative(resolved)

                if glob and not self._matches_glob(rel, glob):
                    continue

                results.append(rel)

                total += 1

                if total >= max_files:
                    return {
                        "root": str(target),
                        "files": results,
                        "total_files": total,
                        "truncated": True,
                    }

        return {
            "root": str(target),
            "files": results,
            "total_files": len(results),
            "truncated": False,
        }

    # --------------------------------------------------------
    # FIND FILES
    # --------------------------------------------------------

    def find_files(
        self,
        pattern: str,
        limit: int = 100,
    ) -> list[str]:

        query = (pattern or "").strip()

        all_files = self.files(MAX_FILES)

        if not query:
            return all_files[:limit]

        is_glob = any(
            char in query
            for char in "*?[]"
        )

        scored: list[tuple[int, str]] = []

        query_folded = fold_vietnamese(query)

        for relative in all_files:

            rel_folded = fold_vietnamese(relative)

            base_folded = fold_vietnamese(
                Path(relative).name
            )

            if is_glob:

                if (
                    fnmatch.fnmatch(rel_folded, query_folded)
                    or fnmatch.fnmatch(base_folded, query_folded)
                ):
                    score = (
                        100
                        if fnmatch.fnmatch(
                            base_folded,
                            query_folded,
                        )
                        else 80
                    )

                    scored.append((score, relative))

            elif base_folded == query_folded:
                scored.append((120, relative))

            elif query_folded in base_folded:
                scored.append((90, relative))

            elif query_folded in rel_folded:
                scored.append((70, relative))

            else:
                parts = [
                    part
                    for part in re.split(
                        r"[\s/_.-]+",
                        query_folded,
                    )
                    if part
                ]

                if parts and all(
                    part in rel_folded
                    for part in parts
                ):
                    scored.append((50, relative))

        scored.sort(
            key=lambda item: (
                -item[0],
                len(item[1]),
                item[1],
            )
        )

        return [
            relative
            for _, relative in scored[:limit]
        ]

    # --------------------------------------------------------
    # READ FILE
    # --------------------------------------------------------

    def read(self, relative: str) -> str:

        target = self.path(
            relative,
            must_exist=True,
        )

        if not target.is_file():
            raise ToolError(
                f"Not a file: {relative}"
            )

        if target.stat().st_size > MAX_FILE:
            raise ToolError(
                "File exceeds maximum readable size."
            )

        try:
            return target.read_bytes().decode("utf-8")

        except UnicodeDecodeError as exc:
            raise ToolError(
                "File is not valid UTF-8 text."
            ) from exc

        except OSError as exc:
            raise ToolError(
                f"Cannot read file: {exc}"
            ) from exc

    # --------------------------------------------------------
    # READ RANGE
    # --------------------------------------------------------

    def read_range(
        self,
        relative: str,
        start_line: int = 1,
        end_line: int = 200,
    ) -> str:

        content = self.read(relative)
        lines = content.splitlines()

        total = len(lines)

        start = max(1, int(start_line))
        end = min(
            total,
            max(start, int(end_line)),
        )

        if end - start > 2000:
            end = start + 2000

        output = [
            f"# {relative} "
            f"(lines {start}-{end} of {total})"
        ]

        for number in range(start, end + 1):
            output.append(
                f"{number:4d} | {lines[number - 1]}"
            )

        return "\n".join(output)

    # --------------------------------------------------------
    # READ ALL
    # --------------------------------------------------------

    def read_all(
        self,
        relative: str = ".",
        limit: int = MAX_READ_ALL,
        glob: str = "",
    ) -> dict[str, Any]:

        target = self.path(
            relative,
            must_exist=True,
        )

        if not target.is_dir():
            raise ToolError(
                f"Not a directory: {relative}"
            )

        limit = max(1, min(int(limit), MAX_READ_ALL))

        results: dict[str, str] = {}
        truncated = False

        for current, names in walk_inside_out(target):

            for name in names:

                file_path = current / name

                try:
                    resolved = file_path.resolve()
                    resolved.relative_to(target)
                except (OSError, ValueError):
                    continue

                if not resolved.is_file():
                    continue

                if self._is_sensitive(resolved):
                    continue

                rel = self.relative(resolved)

                if glob and not self._matches_glob(
                    rel,
                    glob,
                ):
                    continue

                try:
                    if resolved.stat().st_size > MAX_FILE:
                        continue

                    content = resolved.read_bytes().decode("utf-8")

                except (UnicodeDecodeError, OSError):
                    continue

                results[rel] = content

                if len(results) >= limit:
                    truncated = True
                    break

            if truncated:
                break

        return {
            "root": str(target),
            "file_count": len(results),
            "truncated": truncated,
            "files": results,
        }

    # --------------------------------------------------------
    # GLOB
    # --------------------------------------------------------

    @staticmethod
    def _matches_glob(
        relative: str,
        pattern: str,
    ) -> bool:

        if not pattern:
            return True

        pattern = pattern.lower()
        relative = relative.lower()

        return (
            fnmatch.fnmatch(relative, pattern)
            or fnmatch.fnmatch(
                Path(relative).name.lower(),
                pattern,
            )
        )

    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------

    def search(
        self,
        text: str,
        limit: int = 50,
        *,
        regex: bool = False,
        glob: str = "",
        context: int = 0,
        case_sensitive: bool = False,
    ) -> list[str]:

        query = (text or "").strip()

        if not query:
            return []

        flags = (
            0
            if case_sensitive
            else re.IGNORECASE
        )

        pattern = None

        if regex:
            try:
                pattern = re.compile(
                    query,
                    flags,
                )
            except re.error as exc:
                raise ToolError(
                    f"Invalid regex: {exc}"
                ) from exc

        else:
            compare_query = (
                query
                if case_sensitive
                else query.lower()
            )

            folded_query = fold_vietnamese(query)

            word_re = re.compile(
                rf"(?<!\w){re.escape(query)}(?!\w)",
                flags,
            )

        scored = []

        ctx = max(
            0,
            min(int(context), 3),
        )

        for name in self.files(MAX_FILES):

            if not self._matches_glob(name, glob):
                continue

            try:
                content = self.read(name)
            except (ToolError, OSError):
                continue

            lines = content.splitlines()

            for index, line in enumerate(lines):

                matched = False
                score = 0.0

                if regex:

                    if pattern.search(line):
                        matched = True
                        score = 4.0

                else:

                    haystack = (
                        line
                        if case_sensitive
                        else line.lower()
                    )

                    if compare_query in haystack:

                        matched = True

                        score = (
                            6.0
                            if word_re.search(line)
                            else 3.5
                        )

                    elif (
                        not case_sensitive
                        and folded_query
                        in fold_vietnamese(line)
                    ):
                        matched = True
                        score = 2.8

                if not matched:
                    continue

                if _DEF_HINT_RE.match(line):
                    score += 3.0

                if "test" in name.lower():
                    score -= 0.4

                snippet = (
                    f"{name}:{index + 1}: "
                    f"{line.strip()[:200]}"
                )

                if ctx:

                    before = [
                        f"  {name}:{i + 1}: "
                        f"{lines[i].strip()[:160]}"
                        for i in range(
                            max(0, index - ctx),
                            index,
                        )
                    ]

                    after = [
                        f"  {name}:{i + 1}: "
                        f"{lines[i].strip()[:160]}"
                        for i in range(
                            index + 1,
                            min(
                                len(lines),
                                index + 1 + ctx,
                            ),
                        )
                    ]

                    snippet = "\n".join(
                        before + [snippet] + after
                    )

                scored.append(
                    (
                        score,
                        name,
                        index + 1,
                        snippet,
                    )
                )

                if len(scored) >= 10000:
                    break

        scored.sort(
            key=lambda item: (
                -item[0],
                item[1],
                item[2],
            )
        )

        return [
            item[3]
            for item in scored[:limit]
        ]

    # --------------------------------------------------------
    # FIND SYMBOLS
    # --------------------------------------------------------

    def find_symbols(
        self,
        query: str = "",
        limit: int = 30,
        glob: str = "",
    ) -> list[str]:

        query_folded = fold_vietnamese(
            (query or "").strip()
        )

        hits = []

        for name in self.files(MAX_FILES):

            if not self._matches_glob(name, glob):
                continue

            patterns = _SYMBOL_PATTERNS.get(
                Path(name).suffix.lower()
            )

            if not patterns:
                continue

            try:
                content = self.read(name)
            except (ToolError, OSError):
                continue

            for line_number, line in enumerate(
                content.splitlines(),
                start=1,
            ):

                for pattern in patterns:

                    match = pattern.match(line)

                    if not match:
                        continue

                    symbol = match.group(1)

                    symbol_folded = fold_vietnamese(
                        symbol
                    )

                    if not query_folded:
                        score = 1

                    elif symbol_folded == query_folded:
                        score = 100

                    elif symbol_folded.startswith(query_folded):
                        score = 70

                    elif query_folded in symbol_folded:
                        score = 40

                    else:
                        continue

                    hits.append(
                        (
                            score,
                            name,
                            line_number,
                            f"{name}:{line_number}: "
                            f"{symbol} | {line.strip()[:140]}",
                        )
                    )

                    break

        hits.sort(
            key=lambda item: (
                -item[0],
                item[1],
                item[2],
            )
        )

        return [
            item[3]
            for item in hits[:limit]
        ]

    # --------------------------------------------------------
    # STACK DETECTION
    # --------------------------------------------------------

    def detect_stack(self) -> dict[str, Any]:

        all_files = self.files(2000)

        names = {
            Path(path).name.lower()
            for path in all_files
        }

        extensions = {
            Path(path).suffix.lower()
            for path in all_files
        }

        manifests = []
        languages = []
        suggested_tests = []
        suggested_checks = []

        def add_unique(
            target: list,
            item: str,
        ):
            if item not in target:
                target.append(item)

        # Python
        if (
            "pyproject.toml" in names
            or "requirements.txt" in names
            or "setup.py" in names
            or ".py" in extensions
        ):

            add_unique(languages, "python")

            for manifest in (
                "pyproject.toml",
                "requirements.txt",
                "setup.py",
            ):
                if manifest in names:
                    add_unique(manifests, manifest)

            for command in (
                "pytest",
                "unittest",
            ):
                add_unique(suggested_tests, command)

            for command in (
                "compile",
                "ruff",
                "mypy",
                "pip-check",
            ):
                add_unique(suggested_checks, command)

        # JavaScript / TypeScript
        if (
            "package.json" in names
            or ".js" in extensions
            or ".ts" in extensions
            or ".tsx" in extensions
        ):

            is_typescript = (
                ".ts" in extensions
                or ".tsx" in extensions
                or "tsconfig.json" in names
            )

            add_unique(
                languages,
                "typescript"
                if is_typescript
                else "javascript",
            )

            if "package.json" in names:
                add_unique(manifests, "package.json")

            if "tsconfig.json" in names:
                add_unique(manifests, "tsconfig.json")
                add_unique(suggested_checks, "tsc")

            add_unique(suggested_tests, "npm-test")
            add_unique(suggested_checks, "npm-build")
            add_unique(suggested_checks, "npm-lint")

            if "pnpm-lock.yaml" in names:
                add_unique(suggested_tests, "pnpm-test")
                add_unique(suggested_checks, "pnpm-build")

        # Rust
        if (
            "cargo.toml" in names
            or ".rs" in extensions
        ):

            add_unique(languages, "rust")

            if "cargo.toml" in names:
                add_unique(manifests, "Cargo.toml")

            add_unique(suggested_tests, "cargo-test")

            for command in (
                "cargo-check",
                "cargo-clippy",
                "cargo-build",
            ):
                add_unique(suggested_checks, command)

        # Go
        if (
            "go.mod" in names
            or ".go" in extensions
        ):

            add_unique(languages, "go")

            if "go.mod" in names:
                add_unique(manifests, "go.mod")

            add_unique(suggested_tests, "go-test")

            for command in (
                "go-vet",
                "go-build",
            ):
                add_unique(suggested_checks, command)

        # Android / Gradle
        if (
            "androidmanifest.xml" in names
            or "build.gradle" in names
            or "build.gradle.kts" in names
        ):

            add_unique(
                languages,
                "android"
                if "androidmanifest.xml" in names
                else "java/kotlin",
            )

            for manifest in (
                "AndroidManifest.xml",
                "build.gradle",
                "build.gradle.kts",
            ):
                if manifest.lower() in names:
                    add_unique(manifests, manifest)

            add_unique(suggested_tests, "gradle-test")

            for command in (
                "gradle-build",
                "gradle-lint",
            ):
                add_unique(suggested_checks, command)

        # Maven
        if "pom.xml" in names:

            add_unique(languages, "java")
            add_unique(manifests, "pom.xml")
            add_unique(suggested_tests, "mvn-test")
            add_unique(suggested_checks, "mvn-compile")

        # C / C++
        if (
            "cmakelists.txt" in names
            or ".cpp" in extensions
            or ".c" in extensions
        ):

            add_unique(languages, "c/c++")

            if "cmakelists.txt" in names:
                add_unique(
                    manifests,
                    "CMakeLists.txt",
                )

            add_unique(
                suggested_checks,
                "cmake-build",
            )

            add_unique(
                suggested_tests,
                "ctest",
            )

        # .NET
        if any(
            name.endswith(".csproj")
            for name in names
        ):

            add_unique(languages, "dotnet")
            add_unique(suggested_tests, "dotnet-test")
            add_unique(suggested_checks, "dotnet-build")

        # PHP
        if (
            "composer.json" in names
            or ".php" in extensions
        ):

            add_unique(languages, "php")

            if "composer.json" in names:
                add_unique(manifests, "composer.json")

        def available(name: str) -> bool:

            argv = COMMANDS.get(name)

            if not argv:
                return False

            return shutil.which(argv[0]) is not None

        available_tests = [
            command
            for command in suggested_tests
            if available(command)
        ]

        available_checks = [
            command
            for command in suggested_checks
            if available(command)
        ]

        test_files = [
            path
            for path in all_files
            if (
                "test" in Path(path).name.lower()
                or path.startswith("tests/")
            )
        ]

        recommended = ""

        if available_tests:
            recommended = available_tests[0]

        elif available_checks:
            recommended = available_checks[0]

        return {
            "root": str(self.root),
            "languages": languages or ["unknown"],
            "manifests": manifests,
            "file_count": len(all_files),
            "test_files": len(test_files),
            "available_tests": available_tests,
            "available_checks": available_checks,
            "suggested_tests": suggested_tests,
            "suggested_checks": suggested_checks,
            "recommended": recommended,
        }

    # --------------------------------------------------------
    # PROJECT OUTLINE
    # --------------------------------------------------------

    def project_outline(self) -> dict[str, Any]:

        inventory = self.files(MAX_FILES)

        tree: dict[str, Any] = {}

        for relative in inventory:

            parts = Path(relative).parts
            current = tree

            for part in parts:
                current = current.setdefault(
                    part,
                    {},
                )

        def render(
            node: dict,
            depth: int = 0,
        ) -> list[str]:

            output = []

            for name, children in sorted(node.items()):

                output.append(
                    "  " * depth + name
                )

                if children:
                    output.extend(
                        render(
                            children,
                            depth + 1,
                        )
                    )

            return output

        return {
            "root": str(self.root),
            "total_files": len(inventory),
            "tree": "\n".join(render(tree)),
        }

    # --------------------------------------------------------
    # DIFF
    # --------------------------------------------------------

    def diff(
        self,
        relative: str,
        content: str,
    ) -> str:

        target = self.path(relative)

        if target.exists():

            if not target.is_file():
                raise ToolError(
                    "Target is not a file."
                )

            old = self.read(relative)

        else:
            old = ""

        return "".join(
            difflib.unified_diff(
                old.splitlines(True),
                content.splitlines(True),
                "a/" + relative,
                "b/" + relative,
            )
        )

    # --------------------------------------------------------
    # SURGICAL PATCH
    # --------------------------------------------------------

    def prepare_patch(
        self,
        relative: str,
        old: str,
        new: str,
    ) -> tuple[str, str]:

        if not old:
            raise ToolError(
                "Patch requires non-empty old text."
            )

        current = self.read(relative)

        count = current.count(old)

        if count == 0:
            raise ToolError(
                f"Target snippet not found in {relative}. "
                "Read the exact source lines first."
            )

        if count > 1:
            raise ToolError(
                f"Snippet matched {count} locations. "
                "Provide more surrounding context."
            )

        updated = current.replace(
            old,
            new,
            1,
        )

        return (
            updated,
            self.diff(relative, updated),
        )

    # --------------------------------------------------------
    # BACKUP
    # --------------------------------------------------------

    def _backup(
        self,
        target: Path,
    ) -> str:

        if not target.is_file():
            return ""

        relative = target.relative_to(self.root)

        backup_dir = (
            self.backups
            / str(time.time_ns())
        )

        destination = backup_dir / relative

        destination.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        shutil.copy2(
            target,
            destination,
        )

        return str(destination)

    # --------------------------------------------------------
    # WRITE
    # --------------------------------------------------------

    def write(
        self,
        relative: str,
        content: str,
    ) -> str:

        target = self.path(relative, write=True)

        if target.exists() and not target.is_file():
            raise ToolError(
                "Cannot overwrite a directory."
            )

        if len(content.encode("utf-8")) > MAX_FILE:
            raise ToolError(
                "New file exceeds maximum file size."
            )

        backup = self._backup(target)

        target.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Revalidate after parent creation.
        target = self.path(relative, write=True)

        temp_path = None

        try:

            fd, temp_name = tempfile.mkstemp(
                prefix=".phedev-",
                suffix=".tmp",
                dir=str(target.parent),
            )

            temp_path = Path(temp_name)

            with os.fdopen(
                fd,
                "w",
                encoding="utf-8",
                newline="",
            ) as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())

            if target.exists():
                shutil.copymode(
                    target,
                    temp_path,
                )

            os.replace(
                temp_path,
                target,
            )

        except Exception:

            if temp_path and temp_path.exists():
                try:
                    temp_path.unlink()
                except OSError:
                    pass

            raise

        self.refresh()

        return backup

    # --------------------------------------------------------
    # REMOVE FILE
    # --------------------------------------------------------

    def remove_file(
        self,
        relative: str,
    ) -> str:

        target = self.path(
            relative,
            must_exist=True,
            write=True,
        )

        if not target.is_file():
            raise ToolError(
                "Target is not a file."
            )

        backup = self._backup(target)

        target.unlink()

        self.refresh()

        return backup

    # --------------------------------------------------------
    # RUN COMMAND
    # --------------------------------------------------------

    def run(
        self,
        name: str,
        timeout: int = MAX_COMMAND_TIMEOUT,
    ) -> dict[str, Any]:

        if name not in COMMANDS:
            raise ToolError(
                "Command not allowed. Available: "
                + ", ".join(sorted(COMMANDS))
            )

        timeout = max(
            1,
            min(
                int(timeout),
                MAX_COMMAND_TIMEOUT,
            ),
        )

        argv = list(COMMANDS[name])

        executable = shutil.which(argv[0])

        if not executable:
            raise ToolError(
                f"Required program not installed: {argv[0]}"
            )

        argv[0] = executable

        env = os.environ.copy()

        # Reduce accidental exposure of environment secrets.
        for key in list(env):
            upper = key.upper()

            if any(
                token in upper
                for token in (
                    "API_KEY",
                    "TOKEN",
                    "SECRET",
                    "PASSWORD",
                    "PASSWD",
                )
            ):
                env.pop(key, None)

        env["PYTHONDONTWRITEBYTECODE"] = "1"

        try:

            completed = subprocess.run(
                argv,
                cwd=self.root,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=timeout,
                env=env,
                shell=False,
            )

        except subprocess.TimeoutExpired:

            return {
                "command": name,
                "exit_code": -1,
                "output": (
                    f"Timed out after {timeout} seconds."
                ),
                "counts_as_verify": (
                    name in VERIFY_COMMANDS
                ),
                "verified": False,
            }

        output = (
            completed.stdout
            + completed.stderr
        )[-10000:]

        return {
            "command": name,
            "exit_code": completed.returncode,
            "output": output,
            "counts_as_verify": (
                name in VERIFY_COMMANDS
            ),
            "verified": (
                name in VERIFY_COMMANDS
                and completed.returncode == 0
            ),
        }


# ============================================================
# FACTORY
# ============================================================

def create_project_tools(
    root: str | Path | None = None,
    backups: str | Path | None = None,
) -> ProjectTools:

    project_root = (
        Path(root).expanduser().resolve()
        if root is not None
        else Path.cwd().resolve()
    )

    return ProjectTools(
        root=project_root,
        backups=backups,
    )


# ============================================================
# SIMPLE PUBLIC API
# ============================================================

def scan_project(
    root: str | Path | None = None,
) -> dict[str, Any]:

    tools = create_project_tools(root)

    return tools.read_directory(".")


def detect_project_stack(
    root: str | Path | None = None,
) -> dict[str, Any]:

    tools = create_project_tools(root)

    return tools.detect_stack()


def search_project(
    query: str,
    root: str | Path | None = None,
    limit: int = 50,
) -> list[str]:

    tools = create_project_tools(root)

    return tools.search(
        query,
        limit=limit,
    )


def find_project_files(
    query: str,
    root: str | Path | None = None,
    limit: int = 100,
) -> list[str]:

    tools = create_project_tools(root)

    return tools.find_files(
        query,
        limit=limit,
    )