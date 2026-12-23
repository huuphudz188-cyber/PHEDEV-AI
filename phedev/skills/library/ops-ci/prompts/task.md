# Task Prompt — Ops ci

Apply the **Ops ci** (DevOps) skill to: {task}

## Required discipline
- Triage: Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.
- Primary pitfall to check first: secrets in forked PR runs.
- Guardrail: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- Tools to prefer: compile,pip-check

## Steps
1. Cache safely.
2. Pin actions.
3. Fail on errors.

## Done criteria
Pipeline runs from scratch.
