---
name: php-uploads
description: Php uploads (PHP Development) — check size and real type.
category: PHP Development
keywords: file upload php, upload security
aliases: php uploads, php, pdo, composer, laravel, loi php, bao mat php
tools: php-lint
risk: high
---

# Php uploads

## When to use
Use this skill for **PHP Development** tasks involving: file upload php, upload security.

## Triage first
Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.

## Workflow
1. Check size and real type.
2. Generate server file names.
3. Store outside web root.

## Watch out
Trusting the client MIME type.

## Guardrails
Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.

## Verify
Upload a script file and confirm rejection.

## Recommended tools
php-lint
