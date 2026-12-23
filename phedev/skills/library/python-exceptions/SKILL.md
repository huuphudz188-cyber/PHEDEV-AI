---
name: python-exceptions
description: Python exceptions (Python Development) — read the deepest frame in project code.
category: Python Development
keywords: python exception, traceback
aliases: python exceptions, python, py, fastapi, pip, venv, loi python, sua code python
tools: pytest,ruff,mypy,compile,pip-check
risk: low
---

# Python exceptions

## When to use
Use this skill for **Python Development** tasks involving: python exception, traceback.

## Triage first
Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.

## Workflow
1. Read the deepest frame in project code.
2. Catch the narrowest type.
3. Chain with raise from.

## Watch out
Bare except hides KeyboardInterrupt.

## Guardrails
Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.

## Verify
A test raises and asserts the exact type.

## Recommended tools
pytest,ruff,mypy,compile,pip-check
