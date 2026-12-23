---
name: node-npm-audit
description: Node npm audit (Node.js) — commit the lockfile.
category: Node.js
keywords: npm audit, lockfile
aliases: node npm audit, node, nodejs, express, npm, pnpm, backend node
tools: npm-test,npm-lint,npm-build,pnpm-test
risk: medium
---

# Node npm audit

## When to use
Use this skill for **Node.js** tasks involving: npm audit, lockfile.

## Triage first
Check package.json, env startup checks, async error middleware, stream backpressure, and shutdown hooks.

## Workflow
1. Commit the lockfile.
2. Use npm ci.
3. Assess reachability before upgrading.

## Watch out
Forced major upgrades.

## Guardrails
Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.

## Verify
Tests pass after update.

## Recommended tools
npm-test,npm-lint,npm-build,pnpm-test
