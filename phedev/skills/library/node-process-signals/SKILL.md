---
name: node-process-signals
description: Node process signals (Node.js) — stop accepting connections.
category: Node.js
keywords: graceful shutdown, sigterm
aliases: node process signals, node, nodejs, express, npm, pnpm, backend node
tools: npm-test,npm-lint,npm-build,pnpm-test
risk: medium
---

# Node process signals

## When to use
Use this skill for **Node.js** tasks involving: graceful shutdown, sigterm.

## Triage first
Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.

## Workflow
1. Stop accepting connections.
2. Drain with a deadline.
3. Close pools.

## Watch out
Hanging keep-alive sockets.

## Guardrails
Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.

## Verify
Send SIGTERM during a request.

## Recommended tools
npm-test,npm-lint,npm-build,pnpm-test
