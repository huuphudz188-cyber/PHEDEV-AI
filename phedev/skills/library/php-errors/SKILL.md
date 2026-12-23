---
name: php-errors
description: Php errors (PHP Development) — read the server error log.
category: PHP Development
keywords: php fatal, white screen
aliases: php errors, php, pdo, composer, laravel, loi php, bao mat php
tools: php-lint
risk: high
---

# Php errors

## When to use
Use this skill for **PHP Development** tasks involving: php fatal, white screen.

## Triage first
Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.

## Workflow
1. Read the server error log.
2. Disable display_errors in production.
3. Fix the first fatal.

## Watch out
Suppression operator hiding causes.

## Guardrails
Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.

## Verify
Request returns 200 with a clean log.

## Recommended tools
php-lint
