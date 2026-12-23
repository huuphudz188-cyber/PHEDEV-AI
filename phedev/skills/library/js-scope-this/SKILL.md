---
name: js-scope-this
description: Js scope this (JavaScript) — use arrows for callbacks.
category: JavaScript
keywords: this binding, closure
aliases: js scope this, javascript, js, es6, browser, promise, loi js
tools: npm-test,npm-lint,npm-build
risk: medium
---

# Js scope this

## When to use
Use this skill for **JavaScript** tasks involving: this binding, closure.

## Triage first
Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.

## Workflow
1. Use arrows for callbacks.
2. Bind methods passed around.
3. Prefer const.

## Watch out
Stale closures in handlers.

## Guardrails
Use textContent instead of innerHTML for untrusted data; always await or catch promises.

## Verify
Test the callback detached.

## Recommended tools
npm-test,npm-lint,npm-build
