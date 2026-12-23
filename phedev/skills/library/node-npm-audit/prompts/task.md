# Task Prompt — Node npm audit

Apply the **Node npm audit** (Node.js) skill to: {task}

## Required discipline
- Triage: Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.
- Primary pitfall to check first: forced major upgrades.
- Guardrail: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- Tools to prefer: npm-test,npm-lint,npm-build,pnpm-test

## Steps
1. Commit the lockfile.
2. Use npm ci.
3. Assess reachability before upgrading.

## Done criteria
Tests pass after update.
