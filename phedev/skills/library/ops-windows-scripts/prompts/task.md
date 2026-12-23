# Task Prompt — Ops windows scripts

Apply the **Ops windows scripts** (DevOps) skill to: {task}

## Required discipline
- Triage: Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.
- Primary pitfall to check first: execution policy blocking.
- Guardrail: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- Tools to prefer: compile,pip-check

## Steps
1. Quote paths with spaces.
2. Stop on errors.
3. Avoid admin unless needed.

## Done criteria
Run from another directory.
