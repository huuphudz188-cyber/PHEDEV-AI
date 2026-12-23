# Task Prompt — Python environments

Apply the **Python environments** (Python Development) skill to: {task}

## Required discipline
- Triage: Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.
- Primary pitfall to check first: global site-packages leaking in.
- Guardrail: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- Tools to prefer: pytest,ruff,mypy,compile,pip-check

## Steps
1. Recreate a clean venv.
2. Pin direct dependencies.
3. Resolve conflicts from the resolver message.

## Done criteria
Pip check reports no conflicts.
