---
name: php-transactions
description: Php transactions (PHP Development) — use a transaction with row locks.
category: PHP Development
keywords: php transaction, race condition payment
aliases: php transactions, php, pdo, composer, laravel, loi php, bao mat php
tools: php-lint
risk: high
---

# Php transactions

## When to use
Use this skill for **PHP Development** tasks involving: php transaction, race condition payment.

## Triage first
Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.

## Workflow
1. Use a transaction with row locks.
2. Make operations idempotent.
3. Store money as integers.

## Watch out
Double spend on concurrent requests.

## Guardrails
Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.

## Verify
Fire parallel requests.

## Recommended tools
php-lint
