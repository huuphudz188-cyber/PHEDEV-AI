---
name: node-express-errors
description: Node express errors (Node.js) — add a final error handler.
category: Node.js
keywords: express, middleware error
aliases: node express errors, node, nodejs, npm, pnpm, backend node
tools: npm-test,npm-lint,npm-build,pnpm-test
risk: medium
---

# Node express errors

## When to use
Use this skill for **Node.js** tasks involving: express, middleware error.

## Triage first
Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.

## Workflow
1. Add a final error handler.
2. Forward async errors.
3. Hide internals from clients.

## Watch out
Headers sent twice.

## Guardrails
Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.

## Verify
Force a thrown error.

## Recommended tools
npm-test,npm-lint,npm-build,pnpm-test
