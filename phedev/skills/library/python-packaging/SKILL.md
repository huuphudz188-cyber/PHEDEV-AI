---
name: python-packaging
description: Python packaging (Python Development) — declare metadata in pyproject.
category: Python Development
keywords: pyproject, wheel, packaging python
aliases: python packaging, python, py, fastapi, pip, venv, loi python, sua code python
tools: pytest,ruff,mypy,compile,pip-check
risk: low
---

# Python packaging

## When to use
Use this skill for **Python Development** tasks involving: pyproject, wheel, packaging python.

## Triage first
Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.

## Workflow
1. Declare metadata in pyproject.
2. Use an isolated build.
3. Install the wheel in a clean venv.

## Watch out
Data files missing from the wheel.

## Guardrails
Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.

## Verify
Import and run from outside the repo.

## Recommended tools
pytest,ruff,mypy,compile,pip-check
