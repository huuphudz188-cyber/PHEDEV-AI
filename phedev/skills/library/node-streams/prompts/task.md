# Task Prompt — Node streams

Apply the **Node streams** (Node.js) skill to: {task}

## Required discipline
- Triage: Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.
- Primary pitfall to check first: buffering whole files.
- Guardrail: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- Tools to prefer: npm-test,npm-lint,npm-build,pnpm-test

## Steps
1. Use pipeline.
2. Handle error events.
3. Respect write return value.

## Done criteria
Process a file larger than memory budget.
