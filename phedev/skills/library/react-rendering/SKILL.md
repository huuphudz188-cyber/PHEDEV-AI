---
name: react-rendering
description: React rendering (React) — profile first.
category: React
keywords: rerender, react performance, memo
aliases: react rendering, react, jsx, tsx, hooks, frontend, giao dien react
tools: npm-test,npm-build,npm-lint,tsc
risk: low
---

# React rendering

## When to use
Use this skill for **React** tasks involving: rerender, react performance, memo.

## Triage first
Trace component state ownership, effect dependency arrays, cleanup functions, and list keys.

## Workflow
1. Profile first.
2. Move state down.
3. Use stable keys.

## Watch out
Index keys on reorderable lists.

## Guardrails
Keep render pure; abort stale fetches and avoid index keys on reorderable lists.

## Verify
Profiler shows fewer commits.

## Recommended tools
npm-test,npm-build,npm-lint,tsc
