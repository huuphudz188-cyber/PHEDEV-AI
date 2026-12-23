# Task Prompt — Api pagination

Apply the **Api pagination** (API Development) skill to: {task}

## Required discipline
- Triage: Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.
- Primary pitfall to check first: offset skipping rows.
- Guardrail: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- Tools to prefer: pytest,ruff,npm-test

## Steps
1. Use cursor on changing data.
2. Cap page size.
3. Return next token.

## Done criteria
Insert while paging.
