# Task Prompt — Python packaging

Apply the **Python packaging** (Python Development) skill to: {task}

## Required discipline
- Triage: Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.
- Primary pitfall to check first: data files missing from the wheel.
- Guardrail: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- Tools to prefer: pytest,ruff,mypy,compile,pip-check

## Steps
1. Declare metadata in pyproject.
2. Use an isolated build.
3. Install the wheel in a clean venv.

## Done criteria
Import and run from outside the repo.
