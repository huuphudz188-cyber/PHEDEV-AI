---
name: node-env-config
description: Node env config (Node.js) — validate config at startup.
category: Node.js
keywords: process.env, dotenv
aliases: node env config, node, nodejs, express, npm, pnpm, backend node
tools: npm-test,npm-lint,npm-build,pnpm-test
risk: medium
---

# Node env config

## When to use
Use this skill for **Node.js** tasks involving: process.env, dotenv.

## Triage first
Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.

## Workflow
1. Validate config at startup.
2. Keep secrets out of git.
3. Fail fast.

## Watch out
String false treated as true.

## Guardrails
Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.

## Verify
Start with missing variable.

## Recommended tools
npm-test,npm-lint,npm-build,pnpm-test
