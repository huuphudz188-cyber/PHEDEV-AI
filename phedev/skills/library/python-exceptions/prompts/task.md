# Task Prompt — Python exceptions

Apply the **Python exceptions** (Python Development) skill to: {task}

## Required discipline
- Triage: Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.
- Primary pitfall to check first: bare except hides KeyboardInterrupt.
- Guardrail: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- Tools to prefer: pytest,ruff,mypy,compile,pip-check

## Steps
1. Read the deepest frame in project code.
2. Catch the narrowest type.
3. Chain with raise from.

## Done criteria
A test raises and asserts the exact type.
