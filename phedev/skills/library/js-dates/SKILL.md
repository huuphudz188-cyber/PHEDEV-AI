---
name: js-dates
description: Js dates (JavaScript) — store UTC instants.
category: JavaScript
keywords: date javascript, timezone
aliases: js dates, javascript, js, es6, browser, promise, loi js
tools: npm-test,npm-lint,npm-build
risk: medium
---

# Js dates

## When to use
Use this skill for **JavaScript** tasks involving: date javascript, timezone.

## Triage first
Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.

## Workflow
1. Store UTC instants.
2. Format at the edge.
3. Test DST boundaries.

## Watch out
Parsing date-only strings as UTC unknowingly.

## Guardrails
Use textContent instead of innerHTML for untrusted data; always await or catch promises.

## Verify
Tests in two time zones.

## Recommended tools
npm-test,npm-lint,npm-build
