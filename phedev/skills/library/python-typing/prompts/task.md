# Task Prompt — Python typing

Apply the **Python typing** (Python Development) skill to: {task}

## Required discipline
- Triage: Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.
- Primary pitfall to check first: Any silently disables checking.
- Guardrail: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- Tools to prefer: pytest,ruff,mypy,compile,pip-check

## Steps
1. Type public signatures first.
2. Prefer Protocol for duck types.
3. Narrow Optional explicitly.

## Done criteria
Type checker passes without new ignores.
