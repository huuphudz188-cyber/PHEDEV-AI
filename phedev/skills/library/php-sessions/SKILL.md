---
name: php-sessions
description: Php sessions (PHP Development) — regenerate id on login.
category: PHP Development
keywords: php session, login php, csrf
aliases: php sessions, php, pdo, composer, laravel, loi php, bao mat php
tools: php-lint
risk: high
---

# Php sessions

## When to use
Use this skill for **PHP Development** tasks involving: php session, login php, csrf.

## Triage first
Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.

## Workflow
1. Regenerate id on login.
2. Set cookie flags.
3. Verify a CSRF token.

## Watch out
Session fixation.

## Guardrails
Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.

## Verify
Replay an old session id.

## Recommended tools
php-lint
