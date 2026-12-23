---
name: node-streams
description: Node streams (Node.js) — use pipeline.
category: Node.js
keywords: node stream, backpressure
aliases: node streams, node, nodejs, express, npm, pnpm, backend node
tools: npm-test,npm-lint,npm-build,pnpm-test
risk: medium
---

# Node streams

## When to use
Use this skill for **Node.js** tasks involving: node stream, backpressure.

## Triage first
Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.

## Workflow
1. Use pipeline.
2. Handle error events.
3. Respect write return value.

## Watch out
Buffering whole files.

## Guardrails
Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.

## Verify
Process a file larger than memory budget.

## Recommended tools
npm-test,npm-lint,npm-build,pnpm-test
