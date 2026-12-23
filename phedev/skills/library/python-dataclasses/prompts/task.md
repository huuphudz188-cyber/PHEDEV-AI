# Task Prompt — Python dataclasses

Apply the **Python dataclasses** (Python Development) skill to: {task}

## Required discipline
- Triage: Inspect pyproject.toml/requirements.txt, trace the deepest frame in project code, check types and edge cases with read_range.
- Primary pitfall to check first: shared mutable defaults.
- Guardrail: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- Tools to prefer: pytest,ruff,mypy,compile,pip-check

## Steps
1. Use field factories for mutables.
2. Freeze value objects.
3. Validate at input edges.

## Done criteria
Construct twice and confirm no shared state.
