# Task Prompt — Api openapi

Apply the **Api openapi** (API Development) skill to: {task}

## Required discipline
- Triage: Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.
- Primary pitfall to check first: docs drifting.
- Guardrail: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- Tools to prefer: pytest,ruff,npm-test

## Steps
1. Generate from code or spec consistently.
2. Include error schemas.
3. Version breaking changes.

## Done criteria
Validate the spec in CI.
