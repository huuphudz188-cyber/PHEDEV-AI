---
name: python-asyncio
description: Python asyncio (Python Development) — find blocking calls in coroutines.
category: Python Development
keywords: asyncio, coroutine, await
aliases: python asyncio, python, py, fastapi, pip, venv, loi python, sua code python
tools: pytest,ruff,mypy,compile,pip-check
risk: low
---

# Python asyncio

## When to use
Use this skill for **Python Development** tasks involving: asyncio, coroutine, await.

## Triage first
Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.

## Workflow
1. Find blocking calls in coroutines.
2. Use TaskGroup for siblings.
3. Set timeouts at boundaries.

## Watch out
Orphaned tasks swallow exceptions.

## Guardrails
Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.

## Verify
Run with PYTHONASYNCIODEBUG=1.

## Recommended tools
pytest,ruff,mypy,compile,pip-check
