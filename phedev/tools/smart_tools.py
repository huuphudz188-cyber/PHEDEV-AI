
from __future__ import annotations

import ast
import json
import math
import operator
import re
import shutil
import subprocess

from collections import Counter
from pathlib import Path
from typing import Any

from phedev.tools.workspace import ProjectTools, ToolError


# ============================================================
# SAFE CALCULATOR
# ============================================================

def _raise_val(message: str):
    raise ToolError(message)


def _safe_pow(a: Any, b: Any):
    if abs(b) > 1000:
        raise ToolError("Exponent too large (max 1000)")

    value = a ** b

    if isinstance(value, int) and value.bit_length() > 2048:
        raise ToolError("Power result too large")

    return value


_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: _safe_pow,
    ast.BitAnd: operator.and_,
    ast.BitOr: operator.or_,
    ast.BitXor: operator.xor,
    ast.LShift: lambda a, b: (
        a << int(b) if abs(b) <= 64
        else _raise_val("Shift too large")
    ),
    ast.RShift: lambda a, b: (
        a >> int(b) if abs(b) <= 64
        else _raise_val("Shift too large")
    ),
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
    ast.Invert: operator.invert,
}

_MATH_FUNCS = {
    "abs": abs,
    "round": round,
    "min": min,
    "max": max,
    "sqrt": math.sqrt,
    "log": math.log,
    "log2": math.log2,
    "log10": math.log10,
    "ceil": math.ceil,
    "floor": math.floor,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "pow": _safe_pow,
}

_MATH_CONSTS = {
    "pi": math.pi,
    "e": math.e,
    "KB": 1024,
    "MB": 1024 ** 2,
    "GB": 1024 ** 3,
    "TB": 1024 ** 4,
}


def safe_calc(expression: str) -> dict:
    """Evaluate a restricted math expression without eval()."""

    expr = (expression or "").strip()

    if not expr or len(expr) > 240:
        raise ToolError(
            "Expression must contain 1..240 characters"
        )

    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as exc:
        raise ToolError(
            f"Invalid expression syntax: {exc.msg}"
        ) from exc

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

            raise ToolError("Only numeric constants are allowed")

        if isinstance(node, ast.Name):
            if node.id in _MATH_CONSTS:
                return _MATH_CONSTS[node.id]

            raise ToolError(
                f"Unknown symbol: {node.id}"
            )

        if isinstance(node, ast.BinOp):
            operation = _BIN_OPS.get(type(node.op))

            if operation is None:
                raise ToolError("Operator not allowed")

            return operation(
                evaluate(node.left),
                evaluate(node.right),
            )

        if isinstance(node, ast.UnaryOp):
            operation = _UNARY_OPS.get(type(node.op))

            if operation is None:
                raise ToolError("Unary operator not allowed")

            return operation(
                evaluate(node.operand)
            )

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ToolError("Function call not allowed")

            function = _MATH_FUNCS.get(node.func.id)

            if function is None or node.keywords:
                raise ToolError(
                    f"Function not allowed: {node.func.id}"
                )

            args = [
                evaluate(arg)
                for arg in node.args
            ]

            if len(args) > 8:
                raise ToolError("Too many arguments")

            return function(*args)

        raise ToolError(
            f"Disallowed expression node: "
            f"{type(node).__name__}"
        )

    try:
        result = evaluate(tree)
    except (ValueError, OverflowError, ZeroDivisionError) as exc:
        raise ToolError(str(exc)) from exc

    if isinstance(result, float):
        if not math.isfinite(result):
            raise ToolError("Result is not finite")

        result = round(result, 10)

    return {
        "expression": expr,
        "result": result,
    }


# ============================================================
# PYTHON COMPLEXITY
# ============================================================

def _py_complexity(node: ast.AST) -> int:
    score = 1

    for child in ast.walk(node):

        if isinstance(
            child,
            (
                ast.If,
                ast.For,
                ast.AsyncFor,
                ast.While,
                ast.ExceptHandler,
                ast.With,
                ast.AsyncWith,
                ast.IfExp,
            ),
        ):
            score += 1

        elif isinstance(child, ast.BoolOp):
            score += max(
                0,
                len(child.values) - 1,
            )

        elif isinstance(child, ast.comprehension):
            score += 1 + len(child.ifs)

    return score


# ============================================================
# CODE SMELL DETECTION
# ============================================================

_SMELL_PATTERNS = (
    (
        "high",
        "Dynamic code execution",
        re.compile(r"\b(?:eval|exec)\s*\("),
    ),
    (
        "high",
        "Potential shell injection",
        re.compile(r"\bshell\s*=\s*True\b"),
    ),
    (
        "medium",
        "Unsafe pickle deserialization",
        re.compile(r"\bpickle\.loads?\s*\("),
    ),
    (
        "medium",
        "Possible unsafe YAML loading",
        re.compile(
            r"\byaml\.load\s*\((?![^)]*SafeLoader)"
        ),
    ),
    (
        "medium",
        "Possible SQL string formatting",
        re.compile(
            r'(?:SELECT|INSERT|UPDATE|DELETE)'
            r'\s+.{0,40}(?:f["\']|%s|\+\s*\w+)',
            re.I,
        ),
    ),
    (
        "medium",
        "Dangerous innerHTML assignment",
        re.compile(r"\.innerHTML\s*="),
    ),
    (
        "low",
        "TODO/FIXME marker",
        re.compile(r"\b(?:TODO|FIXME|HACK|XXX)\b"),
    ),
)


# ============================================================
# CODE ANALYSIS
# ============================================================

def analyze_code(
    tools: ProjectTools,
    relative: str,
) -> dict:

    content = tools.read(relative)
    lines = content.splitlines()
    extension = Path(relative).suffix.lower()

    result = {
        "path": relative,
        "language": extension.lstrip(".") or "text",
        "lines": len(lines),
        "chars": len(content),
        "functions": [],
        "classes": [],
        "imports": [],
        "issues": [],
    }

    # --------------------------------------------------------
    # PYTHON AST
    # --------------------------------------------------------

    if extension == ".py":

        try:
            tree = ast.parse(
                content,
                filename=relative,
            )

        except SyntaxError as exc:

            result["issues"].append({
                "severity": "high",
                "line": exc.lineno or 1,
                "message": f"SyntaxError: {exc.msg}",
            })

            return result

        for node in tree.body:

            if isinstance(
                node,
                (
                    ast.FunctionDef,
                    ast.AsyncFunctionDef,
                ),
            ):

                complexity = _py_complexity(node)

                result["functions"].append({
                    "name": node.name,
                    "line": node.lineno,
                    "async": isinstance(
                        node,
                        ast.AsyncFunctionDef,
                    ),
                    "args": (
                        len(node.args.args)
                        + len(node.args.kwonlyargs)
                    ),
                    "complexity": complexity,
                    "has_doc": bool(
                        ast.get_docstring(node)
                    ),
                })

                if complexity >= 12:
                    result["issues"].append({
                        "severity": "medium",
                        "line": node.lineno,
                        "message": (
                            f"High complexity ({complexity}) "
                            f"in {node.name}"
                        ),
                    })

            elif isinstance(node, ast.ClassDef):

                methods = [
                    {
                        "name": method.name,
                        "line": method.lineno,
                        "complexity": _py_complexity(method),
                    }
                    for method in node.body
                    if isinstance(
                        method,
                        (
                            ast.FunctionDef,
                            ast.AsyncFunctionDef,
                        ),
                    )
                ]

                result["classes"].append({
                    "name": node.name,
                    "line": node.lineno,
                    "methods": len(methods),
                    "has_doc": bool(
                        ast.get_docstring(node)
                    ),
                })

                for method in methods:

                    if method["complexity"] >= 14:
                        result["issues"].append({
                            "severity": "medium",
                            "line": method["line"],
                            "message": (
                                f"High complexity in "
                                f"{node.name}.{method['name']}"
                            ),
                        })

        for node in ast.walk(tree):

            if isinstance(node, ast.Import):

                for alias in node.names:
                    if alias.name not in result["imports"]:
                        result["imports"].append(alias.name)

            elif isinstance(node, ast.ImportFrom):

                module = (
                    "." * (node.level or 0)
                    + (node.module or "")
                )

                if module and module not in result["imports"]:
                    result["imports"].append(module)

            elif (
                isinstance(node, ast.ExceptHandler)
                and node.type is None
            ):

                result["issues"].append({
                    "severity": "low",
                    "line": node.lineno,
                    "message": (
                        "Bare except: catches "
                        "SystemExit and KeyboardInterrupt"
                    ),
                })

    # --------------------------------------------------------
    # OTHER LANGUAGES
    # --------------------------------------------------------

    else:

        function_pattern = re.compile(
            r"^\s*(?:export\s+|pub\s+|async\s+|"
            r"public\s+|private\s+|protected\s+|"
            r"static\s+|suspend\s+)*"
            r"(?:function|fn|func|fun)\s+"
            r"([A-Za-z_$][\w$]*)"
        )

        class_pattern = re.compile(
            r"^\s*(?:export\s+|pub\s+|public\s+|"
            r"private\s+|abstract\s+|final\s+)*"
            r"(?:class|struct|interface|enum|"
            r"trait|record)\s+"
            r"([A-Za-z_$][\w$]*)"
        )

        import_pattern = re.compile(
            r"""^\s*(?:import|from|use|#include|require)
            \s+["'<]?([A-Za-z0-9_./:@-]+)""",
            re.X,
        )

        for number, line in enumerate(lines, 1):

            match = function_pattern.match(line)

            if match:
                result["functions"].append({
                    "name": match.group(1),
                    "line": number,
                })

            match = class_pattern.match(line)

            if match:
                result["classes"].append({
                    "name": match.group(1),
                    "line": number,
                })

            match = import_pattern.match(line)

            if match:
                module = match.group(1)

                if module not in result["imports"]:
                    result["imports"].append(module)

    # --------------------------------------------------------
    # COMMON QUALITY SCAN
    # --------------------------------------------------------

    for number, line in enumerate(lines, 1):

        for severity, message, pattern in _SMELL_PATTERNS:

            if pattern.search(line):

                if (
                    message == "TODO/FIXME marker"
                    and len(result["issues"]) >= 25
                ):
                    continue

                result["issues"].append({
                    "severity": severity,
                    "line": number,
                    "message": message,
                })

                break

        if len(result["issues"]) >= 40:
            break

    result["imports"] = sorted(
        result["imports"]
    )[:60]

    result["summary"] = (
        f"{relative}: {len(lines)} lines, "
        f"{len(result['classes'])} classes, "
        f"{len(result['functions'])} functions, "
        f"{len(result['imports'])} imports, "
        f"{len(result['issues'])} findings"
    )

    return result


# ============================================================
# DEPENDENCY READER
# ============================================================

def _read_dependencies(
    tools: ProjectTools,
) -> list[str]:

    dependencies: list[str] = []

    files = set(tools.files(300))

    if "pyproject.toml" in files:

        try:
            content = tools.read("pyproject.toml")

            match = re.search(
                r"dependencies\s*=\s*\[(.*?)\]",
                content,
                re.S,
            )

            if match:

                found = re.findall(
                    r'"([^"]+)"|\'([^\']+)\'',
                    match.group(1),
                )

                dependencies.extend(
                    first or second
                    for first, second in found
                )

        except ToolError:
            pass

    if "package.json" in files:

        try:
            package = json.loads(
                tools.read("package.json")
            )

            for section in (
                "dependencies",
                "devDependencies",
            ):

                values = package.get(section, {})

                if isinstance(values, dict):
                    dependencies.extend(
                        sorted(values.keys())[:20]
                    )

        except (ToolError, json.JSONDecodeError):
            pass

    return list(
        dict.fromkeys(
            str(item)
            for item in dependencies
        )
    )[:25]


# ============================================================
# PROJECT OUTLINE
# ============================================================

def project_outline(
    tools: ProjectTools,
    max_files: int = 35,
) -> dict:

    all_files = tools.files(600)
    stack = tools.detect_stack()

    directory_counts: Counter[str] = Counter()
    extension_counts: Counter[str] = Counter()

    entry_points: list[str] = []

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
    }

    for relative in all_files:

        path = Path(relative)

        top = (
            path.parts[0]
            if len(path.parts) > 1
            else "."
        )

        directory_counts[top] += 1

        extension_counts[
            path.suffix.lower() or "(no ext)"
        ] += 1

        if path.name.lower() in entry_names:
            entry_points.append(relative)

    code_extensions = {
        ".py",
        ".js",
        ".ts",
        ".tsx",
        ".jsx",
        ".rs",
        ".go",
        ".java",
        ".kt",
        ".php",
        ".c",
        ".cpp",
    }

    modules = []

    for relative in all_files:

        if Path(relative).suffix.lower() not in code_extensions:
            continue

        if (
            "test" in relative.lower()
            and len(modules) > max_files // 2
        ):
            continue

        symbols = tools.find_symbols(
            "",
            limit=8,
            glob=relative,
        )

        symbol_names = []

        for item in symbols:

            if ":" not in item:
                continue

            symbol_names.append(
                item.split(":", 2)[2]
                .split("|", 1)[0]
                .strip()
            )

        modules.append({
            "path": relative,
            "symbols": symbol_names,
        })

        if len(modules) >= max_files:
            break

    return {
        "root": str(tools.root),
        "stack": stack,
        "file_count": len(all_files),
        "directories": dict(
            directory_counts.most_common(12)
        ),
        "extensions": dict(
            extension_counts.most_common(10)
        ),
        "entry_points": entry_points[:12],
        "dependencies": _read_dependencies(tools),
        "modules": modules,
    }


# ============================================================
# FORMAT OUTLINE
# ============================================================

def format_outline_text(
    outline: dict,
) -> str:

    stack = outline.get("stack", {})

    lines = [
        f"Project: {outline.get('root', '.')}",
        (
            f"Languages: "
            f"{', '.join(stack.get('languages', []))} "
            f"| Files: {outline.get('file_count', 0)} "
            f"| Recommended check: "
            f"{stack.get('recommended') or 'none'}"
        ),
    ]

    if outline.get("entry_points"):
        lines.append(
            "Entry points: "
            + ", ".join(outline["entry_points"])
        )

    if outline.get("dependencies"):
        lines.append(
            "Dependencies: "
            + ", ".join(
                outline["dependencies"][:15]
            )
        )

    if outline.get("directories"):
        lines.append(
            "Directories: "
            + ", ".join(
                f"{name}({count})"
                for name, count
                in outline["directories"].items()
            )
        )

    if not outline.get("file_count"):
        lines.append(
            "(Project is empty. Use write_file "
            "to create a file or final to reply.)"
        )

        return "\n".join(lines)

    lines.append("Key modules:")

    for module in outline.get("modules", [])[:20]:

        symbols = ", ".join(
            module.get("symbols", [])[:6]
        )

        line = f"  - {module['path']}"

        if symbols:
            line += f" [{symbols}]"

        lines.append(line)

    return "\n".join(lines)


# ============================================================
# IMPORT GRAPH
# ============================================================

def import_graph(
    tools: ProjectTools,
    target: str,
) -> dict:

    info = analyze_code(tools, target)

    outgoing = info["imports"]

    target_path = Path(target)

    stem = target_path.stem

    dotted = target.replace(
        "\\",
        "/",
    ).replace(
        "/",
        ".",
    ).removesuffix(
        target_path.suffix
    )

    if dotted.endswith(".__init__"):
        dotted = dotted[:-9]

    needles = [
        name
        for name in {dotted, stem}
        if (
            name
            and len(name) >= 3
            and name not in (
                "__init__",
                "index",
                "main",
            )
        )
    ]

    incoming = []

    if needles:

        supported = {
            ".py",
            ".js",
            ".ts",
            ".tsx",
            ".jsx",
            ".go",
            ".rs",
            ".java",
            ".kt",
        }

        for relative in tools.files(500):

            if relative == target:
                continue

            if Path(relative).suffix.lower() not in supported:
                continue

            try:
                content = tools.read(relative)
            except ToolError:
                continue

            for name in needles:

                pattern = (
                    r"(?:from|import|require|use)"
                    r"\s+['\"]?[^;\n]*\b"
                    + re.escape(name)
                    + r"\b"
                )

                if re.search(pattern, content):

                    incoming.append(relative)
                    break

            if len(incoming) >= 50:
                break

    return {
        "target": target,
        "imports": outgoing,
        "imported_by": sorted(incoming),
    }


# ============================================================
# GIT STATUS
# ============================================================

def git_status_summary(
    tools: ProjectTools,
) -> dict:

    executable = shutil.which("git")

    if not executable:
        return {
            "available": False,
            "reason": "Git executable not installed",
        }

    def run_git(args: list[str]) -> str:

        try:

            completed = subprocess.run(
                [executable, *args],
                cwd=tools.root,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=10,
                shell=False,
            )

            return (
                completed.stdout
                or completed.stderr
            ).strip()[:3000]

        except (
            subprocess.TimeoutExpired,
            OSError,
        ) as exc:

            return f"Git command error: {exc}"

    probe = run_git([
        "rev-parse",
        "--is-inside-work-tree",
    ])

    if probe != "true":
        return {
            "available": False,
            "reason": "Not a Git repository",
        }

    return {
        "available": True,
        "status": run_git([
            "status",
            "-sb",
        ]),
        "diff_stat": run_git([
            "diff",
            "--stat",
        ]),
        "recent_commits": run_git([
            "log",
            "-n",
            "6",
            "--oneline",
        ]),
    }

