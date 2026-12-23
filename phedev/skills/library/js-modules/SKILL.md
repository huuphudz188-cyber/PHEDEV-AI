---
name: js-modules
description: Js modules (JavaScript) — check package type.
category: JavaScript
keywords: esm, commonjs, cannot use import
aliases: js modules, javascript, js, es6, browser, promise, loi js
tools: npm-test,npm-lint,npm-build
risk: medium
---

# Js modules

## When to use
Use this skill for **JavaScript** tasks involving: esm, commonjs, cannot use import.

## Triage first
Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.

## Workflow
1. Check package type.
2. Use one module system.
3. Read the exports map.

## Watch out
Require of an ESM-only package.

## Guardrails
Use textContent instead of innerHTML for untrusted data; always await or catch promises.

## Verify
Run with the target Node version.

## Recommended tools
npm-test,npm-lint,npm-build
