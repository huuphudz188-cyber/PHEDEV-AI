---
name: react-hooks
description: React hooks (React) — list real dependencies.
category: React
keywords: useeffect, react hook, stale state
aliases: react hooks, react, jsx, tsx, hooks, frontend, giao dien react
tools: npm-test,npm-build,npm-lint,tsc
risk: low
---

# React hooks

## When to use
Use this skill for **React** tasks involving: useeffect, react hook, stale state.

## Triage first
Trace component state ownership, effect dependency arrays, cleanup functions, and list keys.

## Workflow
1. List real dependencies.
2. Return cleanup.
3. Derive instead of syncing state.

## Watch out
Effects used for event logic.

## Guardrails
Keep render pure; abort stale fetches and avoid index keys on reorderable lists.

## Verify
StrictMode double mount behaves.

## Recommended tools
npm-test,npm-build,npm-lint,tsc
