# Task Prompt — Node process signals

Apply the **Node process signals** (Node.js) skill to: {task}

## Required discipline
- Triage: Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.
- Primary pitfall to check first: hanging keep-alive sockets.
- Guardrail: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- Tools to prefer: npm-test,npm-lint,npm-build,pnpm-test

## Steps
1. Stop accepting connections.
2. Drain with a deadline.
3. Close pools.

## Done criteria
Send SIGTERM during a request.
