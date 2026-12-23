---
name: js-async
description: Js async (JavaScript) — await or return every promise.
category: JavaScript
keywords: promise, unhandled rejection, async javascript
aliases: js async, javascript, js, es6, browser, loi js
tools: npm-test,npm-lint,npm-build
risk: medium
---

# Js async

## When to use
Use this skill for **JavaScript** tasks involving: promise, unhandled rejection, async javascript.

## Triage first
Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.

## Workflow
1. Await or return every promise.
2. Use allSettled where partial failure is fine.
3. Add abort signals.

## Watch out
ForEach with async callbacks.

## Guardrails
Use textContent instead of innerHTML for untrusted data; always await or catch promises.

## Verify
Rejection test.

## Recommended tools
npm-test,npm-lint,npm-build
