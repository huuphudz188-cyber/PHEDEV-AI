# Task Prompt — React rendering

Apply the **React rendering** (React) skill to: {task}

## Required discipline
- Triage: Trace component state ownership, effect dependency arrays, cleanup functions, and list keys.
- Primary pitfall to check first: index keys on reorderable lists.
- Guardrail: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- Tools to prefer: npm-test,npm-build,npm-lint,tsc

## Steps
1. Profile first.
2. Move state down.
3. Use stable keys.

## Done criteria
Profiler shows fewer commits.
