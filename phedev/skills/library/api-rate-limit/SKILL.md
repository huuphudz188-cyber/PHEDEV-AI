---
name: api-rate-limit
description: Api rate limit (API Development) — choose key and window.
category: API Development
keywords: rate limit, 429
aliases: api rate limit, api, rest, http, endpoint, sse, openapi, thiet ke api
tools: pytest,ruff,npm-test
risk: medium
---

# Api rate limit

## When to use
Use this skill for **API Development** tasks involving: rate limit, 429.

## Triage first
Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.

## Workflow
1. Choose key and window.
2. Return Retry-After.
3. Bound memory.

## Watch out
Limits per process only in clusters.

## Guardrails
Authorize per object, compare secrets in constant time, and enforce request size/rate limits.

## Verify
Burst test.

## Recommended tools
pytest,ruff,npm-test
