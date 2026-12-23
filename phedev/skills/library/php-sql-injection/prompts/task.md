# Task Prompt — Php sql injection

Apply the **Php sql injection** (PHP Development) skill to: {task}

## Required discipline
- Triage: Inspect php entry points, SQL/upload/session flows, and server error logs starting at the first fatal.
- Primary pitfall to check first: concatenating ORDER BY input.
- Guardrail: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- Tools to prefer: php-lint

## Steps
1. Bind all values.
2. Allow-list identifiers.
3. Disable emulated prepares where possible.

## Done criteria
Submit quote payloads in a test env.
