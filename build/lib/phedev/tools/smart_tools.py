"""High-intelligence zero-dependency engineering tools for PHEDEV AI VIP 3.0.

All tools are strictly read-only (no shell, no eval, workspace-confined).
"""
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

from phedev.tools.workspace import ToolError, Workspace

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: lambda a, b: _safe_pow(a, b),
    ast.BitAnd: operator.and_,
    ast.BitOr: operator.or_,
    ast.BitXor: operator.xor,
    ast.LShift: lambda a, b: a << int(b) if abs(b) <= 64 else _raise_val("shift too large"),
    ast.RShift: lambda a, b: a >> int(b) if abs(b) <= 64 else _raise_val("shift too large"),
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
    "pow": lambda a, b: _safe_pow(a, b),
}
_MATH_CONSTS = {
    "pi": math.pi,
    "e": math.e,
    "KB": 1024,
    "MB": 1024**2,
    "GB": 1024**3,
    "TB": 1024**4,
}


def _raise_val(msg: str):
    raise ToolError(msg)


def _safe_pow(a, b):
    if abs(b) > 1000:
        raise ToolError("Exponent too large (max 1000)")
    val = a ** b
    if isinstance(val, int) and val.bit_length() > 2048:
        raise ToolError("Power result too large")
    return val


def safe_calc(expression: str) -> dict:
    """Safely evaluate a math/unit expression via AST (never uses eval())."""
    expr = (expression or "").strip()
    if not expr or len(expr) > 240:
        raise ToolError("Expression must be 1..240 characters")
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as exc:
        raise ToolError(f"Invalid expression syntax: {exc.msg}") from exc

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in _MATH_CONSTS:
                return _MATH_CONSTS[node.id]
            raise ToolError(f"Unknown symbol: {node.id}")
        if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
            return _BIN_OPS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
            return _UNARY_OPS[type(node.op)](_eval(node.operand))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            fn = _MATH_FUNCS.get(node.func.id)
            if not fn or node.keywords:
                raise ToolError(f"Function not allowed: {node.func.id}")
            args = [_eval(a) for a in node.args]
            if len(args) > 8:
                raise ToolError("Too many arguments")
            return fn(*args)
        raise ToolError(f"Disallowed expression node: {type(node).__name__}")

    result = _eval(tree)
    if isinstance(result, float):
        if math.isnan(result) or math.isinf(result):
            raise ToolError("Result is not finite")
        result = round(result, 10)
    return {"expression": expr, "result": result}


def _py_complexity(node: ast.AST) -> int:
    """Approximate cyclomatic complexity of a Python function AST node."""
    score = 1
    for child in ast.walk(node):
        if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.IfExp)):
            score += 1
        elif isinstance(child, ast.BoolOp):
            score += max(0, len(child.values) - 1)
        elif isinstance(child, ast.comprehension):
            score += 1 + len(child.ifs)
    return score


_SMELL_PATTERNS: tuple[tuple[str, str, re.Pattern], ...] = (
    ("high", "Dynamic code execution (eval/exec)", re.compile(r"\b(?:eval|exec)\s*\(")),
    ("high", "Potential shell injection (shell=True)", re.compile(r"\bshell\s*=\s*True\b")),
    ("medium", "Unsafe pickle deserialization", re.compile(r"\bpickle\.loads?\s*\(")),
    ("medium", "Possible YAML load without SafeLoader", re.compile(r"\byaml\.load\s*\((?![^)]*SafeLoader)")),
    ("medium", "Possible SQL string formatting", re.compile(r'(?:SELECT|INSERT|UPDATE|DELETE)\s+.{0,40}(?:f["\']|%s|\+\s*\w+)', re.I)),
    ("medium", "Dangerous innerHTML assignment", re.compile(r"\.innerHTML\s*=")),
    ("low", "TODO/FIXME marker", re.compile(r"\b(?:TODO|FIXME|HACK|XXX)\b")),
)


def analyze_code(workspace: Workspace, relative: str) -> dict:
    """Inspect code structure, complexity, imports, and common static smells."""
    content = workspace.read(relative)
    lines = content.splitlines()
    ext = Path(relative).suffix.lower()
    result: dict = {
        "path": relative,
        "language": ext.lstrip(".") or "text",
        "lines": len(lines),
        "chars": len(content),
        "functions": [],
        "classes": [],
        "imports": [],
        "issues": [],
    }

    if ext == ".py":
        try:
            tree = ast.parse(content, filename=relative)
        except SyntaxError as exc:
            result["issues"].append({
                "severity": "high",
                "line": exc.lineno or 1,
                "message": f"SyntaxError: {exc.msg}",
            })
            return result

        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                comp = _py_complexity(node)
                info = {
                    "name": node.name,
                    "line": node.lineno,
                    "async": isinstance(node, ast.AsyncFunctionDef),
                    "args": len(node.args.args) + len(node.args.kwonlyargs),
                    "complexity": comp,
                    "has_doc": bool(ast.get_docstring(node)),
                }
                result["functions"].append(info)
                if comp >= 12:
                    result["issues"].append({
                        "severity": "medium",
                        "line": node.lineno,
                        "message": f"High complexity ({comp}) in `{node.name}` — consider splitting.",
                    })
            elif isinstance(node, ast.ClassDef):
                methods = [
                    {"name": n.name, "line": n.lineno, "complexity": _py_complexity(n)}
                    for n in node.body
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                ]
                result["classes"].append({
                    "name": node.name,
                    "line": node.lineno,
                    "methods": len(methods),
                    "has_doc": bool(ast.get_docstring(node)),
                })
                for m in methods:
                    if m["complexity"] >= 14:
                        result["issues"].append({
                            "severity": "medium",
                            "line": m["line"],
                            "message": f"High complexity ({m['complexity']}) in `{node.name}.{m['name']}`.",
                        })

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name not in result["imports"]:
                        result["imports"].append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                mod = ("." * (node.level or 0)) + (node.module or "")
                if mod and mod not in result["imports"]:
                    result["imports"].append(mod)
            elif isinstance(node, ast.ExceptHandler) and node.type is None:
                result["issues"].append({
                    "severity": "low",
                    "line": node.lineno,
                    "message": "Bare `except:` catches SystemExit/KeyboardInterrupt — catch specific exceptions.",
                })
    else:
        # Generic symbol & import extraction for non-Python files
        fn_re = re.compile(r"^\s*(?:export\s+|pub\s+|async\s+|public\s+|private\s+|protected\s+|static\s+|suspend\s+)*(?:function|fn|func|fun)\s+([A-Za-z_$][\w$]*)")
        cls_re = re.compile(r"^\s*(?:export\s+|pub\s+|public\s+|private\s+|abstract\s+|final\s+)*(?:class|struct|interface|enum|trait|record)\s+([A-Za-z_$][\w$]*)")
        imp_re = re.compile(r"""^\s*(?:import|from|use|#include|require)\s+["'<]?([A-Za-z0-9_./:@-]+)""")
        for idx, line in enumerate(lines, 1):
            if m := fn_re.match(line):
                result["functions"].append({"name": m.group(1), "line": idx})
            elif m := cls_re.match(line):
                result["classes"].append({"name": m.group(1), "line": idx})
            elif m := imp_re.match(line):
                mod = m.group(1)
                if mod not in result["imports"]:
                    result["imports"].append(mod)

    # Common security / quality regex scan
    for idx, line in enumerate(lines, 1):
        for sev, msg, pat in _SMELL_PATTERNS:
            if pat.search(line):
                if msg == "TODO/FIXME marker" and len(result["issues"]) >= 25:
                    continue
                result["issues"].append({"severity": sev, "line": idx, "message": msg})
                break
        if len(result["issues"]) >= 40:
            break

    result["imports"] = sorted(result["imports"])[:60]
    result["summary"] = (
        f"{relative}: {len(lines)} lines, {len(result['classes'])} classes, "
        f"{len(result['functions'])} functions, {len(result['imports'])} imports, "
        f"{len(result['issues'])} findings"
    )
    return result


def _read_dependencies(workspace: Workspace) -> list[str]:
    deps: list[str] = []
    files = set(workspace.files(300))
    if "pyproject.toml" in files:
        try:
            text = workspace.read("pyproject.toml")
            m = re.search(r"dependencies\s*=\s*\[(.*?)\]", text, re.S)
            if m:
                deps.extend(re.findall(r'"([^"]+)"|\'([^\']+)\'', m.group(1)))
                deps = [a or b for a, b in deps if (a or b)]
        except ToolError:
            pass
    if "package.json" in files:
        try:
            pkg = json.loads(workspace.read("package.json"))
            for sec in ("dependencies", "devDependencies"):
                if isinstance(pkg.get(sec), dict):
                    deps.extend(sorted(pkg[sec].keys())[:20])
        except (ToolError, json.JSONDecodeError):
            pass
    return list(dict.fromkeys(str(d) for d in deps))[:25]


def project_outline(workspace: Workspace, max_files: int = 35) -> dict:
    """Build a compact architectural outline of the workspace."""
    all_files = workspace.files(600)
    stack = workspace.detect_stack()
    dir_counts: Counter[str] = Counter()
    ext_counts: Counter[str] = Counter()
    entries: list[str] = []
    entry_names = {"main.py", "app.py", "server.py", "__main__.py", "index.js", "index.ts", "main.go", "main.rs", "index.html"}

    for rel in all_files:
        p = Path(rel)
        top = p.parts[0] if len(p.parts) > 1 else "."
        dir_counts[top] += 1
        ext_counts[p.suffix.lower() or "(no ext)"] += 1
        if p.name.lower() in entry_names or (p.name == "app.py" and len(p.parts) <= 3):
            entries.append(rel)

    code_exts = {".py", ".js", ".ts", ".tsx", ".jsx", ".rs", ".go", ".java", ".kt", ".php", ".c", ".cpp"}
    modules: list[dict] = []
    for rel in all_files:
        if Path(rel).suffix.lower() not in code_exts:
            continue
        if "test" in rel.lower() and len(modules) > max_files // 2:
            continue
        syms = workspace.find_symbols("", limit=8, glob=rel)
        sym_names = [s.split(":", 2)[2].split("|", 1)[0].strip() for s in syms if ":" in s]
        modules.append({"path": rel, "symbols": sym_names})
        if len(modules) >= max_files:
            break

    return {
        "root": str(workspace.root),
        "stack": stack,
        "file_count": len(all_files),
        "directories": dict(dir_counts.most_common(12)),
        "extensions": dict(ext_counts.most_common(10)),
        "entry_points": entries[:12],
        "dependencies": _read_dependencies(workspace),
        "modules": modules,
    }


def format_outline_text(outline: dict) -> str:
    st = outline["stack"]
    lines = [
        f"Project: {outline['root']}",
        f"Languages: {', '.join(st.get('languages', []))} | Files: {outline['file_count']} | Recommended check: {st.get('recommended') or 'none'}",
    ]
    if outline["entry_points"]:
        lines.append("Entry points: " + ", ".join(outline["entry_points"]))
    if outline["dependencies"]:
        lines.append("Dependencies: " + ", ".join(outline["dependencies"][:15]))
    if outline["directories"]:
        lines.append("Directories: " + ", ".join(f"{k}({v})" for k, v in outline["directories"].items()))
    lines.append("Key modules:")
    for mod in outline["modules"][:20]:
        sym_str = ", ".join(mod["symbols"][:6])
        lines.append(f"  - {mod['path']}" + (f" [{sym_str}]" if sym_str else ""))
    return "\n".join(lines)


def import_graph(workspace: Workspace, target: str) -> dict:
    """Compute outgoing imports and incoming reverse dependencies for a file."""
    info = analyze_code(workspace, target)
    outgoing = info["imports"]
    target_path = Path(target)
    stem = target_path.stem
    dotted = target.replace("/", ".").removesuffix(target_path.suffix)
    if dotted.endswith(".__init__"):
        dotted = dotted[:-9]
    needles = [n for n in {dotted, stem} if n and len(n) >= 3 and n not in ("__init__", "index", "main")]
    incoming: list[str] = []

    if needles:
        for rel in workspace.files(500):
            if rel == target:
                continue
            if Path(rel).suffix.lower() not in (".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".kt"):
                continue
            try:
                text = workspace.read(rel)
            except ToolError:
                continue
            for n in needles:
                if re.search(rf"(?:from|import|require|use)\s+['\"]?[^;\n]*\b{re.escape(n)}\b", text):
                    incoming.append(rel)
                    break
            if len(incoming) >= 50:
                break

    return {
        "target": target,
        "imports": outgoing,
        "imported_by": sorted(incoming),
    }


def git_status_summary(workspace: Workspace) -> dict:
    """Safe read-only git summary (status, recent commits, diff stat)."""
    exe = shutil.which("git")
    if not exe:
        return {"available": False, "reason": "git executable not installed"}
    if not (workspace.root / ".git").exists():
        # Check parent dirs quickly via git rev-parse
        probe = subprocess.run(
            [exe, "rev-parse", "--is-inside-work-tree"],
            cwd=workspace.root,
            capture_output=True,
            text=True,
            timeout=10,
        )
        if probe.returncode != 0:
            return {"available": False, "reason": "not a git repository"}

    def _run(args: list[str]) -> str:
        done = subprocess.run(
            [exe] + args,
            cwd=workspace.root,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=10,
        )
        return (done.stdout or done.stderr).strip()[:3000]

    return {
        "available": True,
        "status": _run(["status", "-sb"]),
        "diff_stat": _run(["diff", "--stat"]),
        "recent_commits": _run(["log", "-n", "6", "--oneline"]),
    }
