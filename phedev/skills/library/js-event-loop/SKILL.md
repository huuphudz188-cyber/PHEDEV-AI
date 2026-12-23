---
name: js-event-loop
description: Js event loop (JavaScript) — find synchronous hot paths.
category: JavaScript
keywords: event loop, blocking javascript
aliases: js event loop, javascript, js, es6, browser, promise, loi js
tools: npm-test,npm-lint,npm-build
risk: medium
---

# Js event loop

## When to use
Use this skill for **JavaScript** tasks involving: event loop, blocking javascript.

## Triage first
Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.

## Workflow
1. Find synchronous hot paths.
2. Chunk or use workers.
3. Stream large data.

## Watch out
Microtask starvation.

## Guardrails
Use textContent instead of innerHTML for untrusted data; always await or catch promises.

## Verify
Measure event loop delay.

## Recommended tools
npm-test,npm-lint,npm-build
