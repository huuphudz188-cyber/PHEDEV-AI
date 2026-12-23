# Task Prompt — Node memory leak

Apply the **Node memory leak** (Node.js) skill to: {task}

## Required discipline
- Triage: Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.
- Primary pitfall to check first: listeners added per request.
- Guardrail: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- Tools to prefer: npm-test,npm-lint,npm-build,pnpm-test

## Steps
1. Take heap snapshots.
2. Compare retained objects.
3. Bound caches.

## Done criteria
Memory plateaus under load.
