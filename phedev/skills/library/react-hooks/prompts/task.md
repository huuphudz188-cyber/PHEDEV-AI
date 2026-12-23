# Task Prompt — React hooks

Apply the **React hooks** (React) skill to: {task}

## Required discipline
- Triage: Trace component state ownership, effect dependency arrays, cleanup functions, and list keys.
- Primary pitfall to check first: effects used for event logic.
- Guardrail: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- Tools to prefer: npm-test,npm-build,npm-lint,tsc

## Steps
1. List real dependencies.
2. Return cleanup.
3. Derive instead of syncing state.

## Done criteria
StrictMode double mount behaves.
