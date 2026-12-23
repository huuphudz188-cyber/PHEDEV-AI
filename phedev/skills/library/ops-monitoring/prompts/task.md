# Task Prompt — Ops monitoring

Apply the **Ops monitoring** (DevOps) skill to: {task}

## Required discipline
- Triage: Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.
- Primary pitfall to check first: logging secrets.
- Guardrail: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- Tools to prefer: compile,pip-check

## Steps
1. Expose health.
2. Log with levels and rotation.
3. Alert on symptoms.

## Done criteria
Induced failure is visible.
