# Task Prompt — Api rate limit

Apply the **Api rate limit** (API Development) skill to: {task}

## Required discipline
- Triage: Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.
- Primary pitfall to check first: limits per process only in clusters.
- Guardrail: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- Tools to prefer: pytest,ruff,npm-test

## Steps
1. Choose key and window.
2. Return Retry-After.
3. Bound memory.

## Done criteria
Burst test.
