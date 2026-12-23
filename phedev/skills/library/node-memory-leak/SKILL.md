---
name: node-memory-leak
description: Node memory leak (Node.js) — take heap snapshots.
category: Node.js
keywords: node heap, out of memory node
aliases: node memory leak, node, nodejs, express, npm, pnpm, backend node
tools: npm-test,npm-lint,npm-build,pnpm-test
risk: medium
---

# Node memory leak

## When to use
Use this skill for **Node.js** tasks involving: node heap, out of memory node.

## Triage first
Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.

## Workflow
1. Take heap snapshots.
2. Compare retained objects.
3. Bound caches.

## Watch out
Listeners added per request.

## Guardrails
Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.

## Verify
Memory plateaus under load.

## Recommended tools
npm-test,npm-lint,npm-build,pnpm-test
