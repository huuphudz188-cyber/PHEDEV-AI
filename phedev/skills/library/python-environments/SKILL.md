---
name: python-environments
description: Python environments (Python Development) — recreate a clean venv.
category: Python Development
keywords: venv, pip, dependency conflict
aliases: python environments, python, py, fastapi, loi python, sua code python
tools: pytest,ruff,mypy,compile,pip-check
risk: low
---

# Python environments

## When to use
Use this skill for **Python Development** tasks involving: venv, pip, dependency conflict.

## Triage first
Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.

## Workflow
1. Recreate a clean venv.
2. Pin direct dependencies.
3. Resolve conflicts from the resolver message.

## Watch out
Global site-packages leaking in.

## Guardrails
Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.

## Verify
Pip check reports no conflicts.

## Recommended tools
pytest,ruff,mypy,compile,pip-check
