# Task Prompt — Php errors

Apply the **Php errors** (PHP Development) skill to: {task}

## Required discipline
- Triage: Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.
- Primary pitfall to check first: suppression operator hiding causes.
- Guardrail: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- Tools to prefer: php-lint

## Steps
1. Read the server error log.
2. Disable display_errors in production.
3. Fix the first fatal.

## Done criteria
Request returns 200 with a clean log.
