# Task Prompt — Node express errors

Apply the **Node express errors** (Node.js) skill to: {task}

## Required discipline
- Triage: Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.
- Primary pitfall to check first: headers sent twice.
- Guardrail: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- Tools to prefer: npm-test,npm-lint,npm-build,pnpm-test

## Steps
1. Add a final error handler.
2. Forward async errors.
3. Hide internals from clients.

## Done criteria
Force a thrown error.
