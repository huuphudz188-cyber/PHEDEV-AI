# Task Prompt — Node env config

Apply the **Node env config** (Node.js) skill to: {task}

## Required discipline
- Triage: Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.
- Primary pitfall to check first: string false treated as true.
- Guardrail: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- Tools to prefer: npm-test,npm-lint,npm-build,pnpm-test

## Steps
1. Validate config at startup.
2. Keep secrets out of git.
3. Fail fast.

## Done criteria
Start with missing variable.
