---
name: python-typing
description: Python typing (Python Development) — type public signatures first.
category: Python Development
keywords: type hints, mypy, pyright
aliases: python typing, python, py, fastapi, pip, venv, loi python, sua code python
tools: pytest,ruff,mypy,compile,pip-check
risk: low
---

# Python typing

## When to use
Use this skill for **Python Development** tasks involving: type hints, mypy, pyright.

## Triage first
Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.

## Workflow
1. Type public signatures first.
2. Prefer Protocol for duck types.
3. Narrow Optional explicitly.

## Watch out
Any silently disables checking.

## Guardrails
Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.

## Verify
Type checker passes without new ignores.

## Recommended tools
pytest,ruff,mypy,compile,pip-check
