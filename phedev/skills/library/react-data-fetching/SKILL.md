---
name: react-data-fetching
description: React data fetching (React) — abort stale requests.
category: React
keywords: react fetch, race condition react
aliases: react data fetching, react, jsx, tsx, hooks, frontend, giao dien react
tools: npm-test,npm-build,npm-lint,tsc
risk: low
---

# React data fetching

## When to use
Use this skill for **React** tasks involving: react fetch, race condition react.

## Triage first
Trace component state ownership, effect dependency arrays, cleanup functions, and list keys.

## Workflow
1. Abort stale requests.
2. Model loading and error.
3. Cache by key.

## Watch out
Late response overwriting newer.

## Guardrails
Keep render pure; abort stale fetches and avoid index keys on reorderable lists.

## Verify
Switch inputs quickly.

## Recommended tools
npm-test,npm-build,npm-lint,tsc
