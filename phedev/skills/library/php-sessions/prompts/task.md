# Task Prompt — Php sessions

Apply the **Php sessions** (PHP Development) skill to: {task}

## Required discipline
- Triage: Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.
- Primary pitfall to check first: session fixation.
- Guardrail: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- Tools to prefer: php-lint

## Steps
1. Regenerate id on login.
2. Set cookie flags.
3. Verify a CSRF token.

## Done criteria
Replay an old session id.
