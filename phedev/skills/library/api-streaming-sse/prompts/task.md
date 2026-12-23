# Task Prompt — Api streaming sse

Apply the **Api streaming sse** (API Development) skill to: {task}

## Required discipline
- Triage: Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.
- Primary pitfall to check first: proxy buffering.
- Guardrail: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- Tools to prefer: pytest,ruff,npm-test

## Steps
1. Frame events with blank lines.
2. Handle disconnects.
3. Send a terminal event.

## Done criteria
Client cancels mid-stream.
