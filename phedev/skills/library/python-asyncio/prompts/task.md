# Task Prompt — Python asyncio

Apply the **Python asyncio** (Python Development) skill to: {task}

## Required discipline
- Triage: Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.
- Primary pitfall to check first: orphaned tasks swallow exceptions.
- Guardrail: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- Tools to prefer: pytest,ruff,mypy,compile,pip-check

## Steps
1. Find blocking calls in coroutines.
2. Use TaskGroup for siblings.
3. Set timeouts at boundaries.

## Done criteria
Run with PYTHONASYNCIODEBUG=1.
