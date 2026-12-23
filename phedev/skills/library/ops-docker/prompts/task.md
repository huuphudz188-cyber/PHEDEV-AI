# Task Prompt — Ops docker

Apply the **Ops docker** (DevOps) skill to: {task}

## Required discipline
- Triage: Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.
- Primary pitfall to check first: secrets baked into layers.
- Guardrail: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- Tools to prefer: compile,pip-check

## Steps
1. Use a small pinned base.
2. Multi-stage builds.
3. Run as non-root.

## Done criteria
Image starts and healthcheck passes.
