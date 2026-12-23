# Task Prompt — Php transactions

Apply the **Php transactions** (PHP Development) skill to: {task}

## Required discipline
- Triage: Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.
- Primary pitfall to check first: double spend on concurrent requests.
- Guardrail: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- Tools to prefer: php-lint

## Steps
1. Use a transaction with row locks.
2. Make operations idempotent.
3. Store money as integers.

## Done criteria
Fire parallel requests.
