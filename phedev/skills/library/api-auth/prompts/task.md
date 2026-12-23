# Task Prompt — Api auth

Apply the **Api auth** (API Development) skill to: {task}

## Required discipline
- Triage: Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.
- Primary pitfall to check first: trusting client-supplied user ids.
- Guardrail: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- Tools to prefer: pytest,ruff,npm-test

## Steps
1. Compare secrets in constant time.
2. Expire tokens.
3. Authorise per object.

## Done criteria
Request another user's object.
