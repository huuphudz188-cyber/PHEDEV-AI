---
name: js-dom-security
description: Js dom security (JavaScript) — use textContent by default.
category: JavaScript
keywords: xss, innerhtml
aliases: js dom security, javascript, js, es6, browser, promise, loi js
tools: npm-test,npm-lint,npm-build
risk: medium
---

# Js dom security

## When to use
Use this skill for **JavaScript** tasks involving: xss, innerhtml.

## Triage first
Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.

## Workflow
1. Use textContent by default.
2. Escape before templating.
3. Set a CSP.

## Watch out
Trusting URL fragments.

## Guardrails
Use textContent instead of innerHTML for untrusted data; always await or catch promises.

## Verify
Inject markup strings.

## Recommended tools
npm-test,npm-lint,npm-build
