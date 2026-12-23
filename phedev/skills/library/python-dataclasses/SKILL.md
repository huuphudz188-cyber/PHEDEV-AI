---
name: python-dataclasses
description: Python dataclasses (Python Development) — use field factories for mutables.
category: Python Development
keywords: dataclass, pydantic model
aliases: python dataclasses, python, py, fastapi, pip, venv, loi python, sua code python
tools: pytest,ruff,mypy,compile,pip-check
risk: low
---

# Python dataclasses

## When to use
Use this skill for **Python Development** tasks involving: dataclass, pydantic model.

## Triage first
Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.

## Workflow
1. Use field factories for mutables.
2. Freeze value objects.
3. Validate at input edges.

## Watch out
Shared mutable defaults.

## Guardrails
Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.

## Verify
Construct twice and confirm no shared state.

## Recommended tools
pytest,ruff,mypy,compile,pip-check
