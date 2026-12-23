---
name: php-sql-injection
description: Php sql injection (PHP Development) — bind all values.
category: PHP Development
keywords: sql injection, pdo, prepared statement
aliases: php sql injection, php, composer, laravel, loi php, bao mat php
tools: php-lint
risk: high
---

# Php sql injection

## When to use
Use this skill for **PHP Development** tasks involving: sql injection, pdo, prepared statement.

## Triage first
Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.

## Workflow
1. Bind all values.
2. Allow-list identifiers.
3. Disable emulated prepares where possible.

## Watch out
Concatenating ORDER BY input.

## Guardrails
Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.

## Verify
Submit quote payloads in a test env.

## Recommended tools
php-lint
