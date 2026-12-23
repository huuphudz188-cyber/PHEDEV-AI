# Task Prompt — React data fetching

Apply the **React data fetching** (React) skill to: {task}

## Required discipline
- Triage: Trace component state ownership, effect dependency arrays, cleanup functions, and list keys.
- Primary pitfall to check first: late response overwriting newer.
- Guardrail: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- Tools to prefer: npm-test,npm-build,npm-lint,tsc

## Steps
1. Abort stale requests.
2. Model loading and error.
3. Cache by key.

## Done criteria
Switch inputs quickly.
