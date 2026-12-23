# Task Prompt — Php uploads

Apply the **Php uploads** (PHP Development) skill to: {task}

## Required discipline
- Triage: Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.
- Primary pitfall to check first: trusting the client MIME type.
- Guardrail: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- Tools to prefer: php-lint

## Steps
1. Check size and real type.
2. Generate server file names.
3. Store outside web root.

## Done criteria
Upload a script file and confirm rejection.
