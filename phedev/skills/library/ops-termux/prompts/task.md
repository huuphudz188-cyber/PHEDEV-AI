# Task Prompt — Ops termux

Apply the **Ops termux** (DevOps) skill to: {task}

## Required discipline
- Triage: Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.
- Primary pitfall to check first: assuming glibc wheels exist.
- Guardrail: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- Tools to prefer: compile,pip-check

## Steps
1. Install with pkg.
2. Use wake lock for long runs.
3. Expect background killing.

## Done criteria
Fresh Termux install.
