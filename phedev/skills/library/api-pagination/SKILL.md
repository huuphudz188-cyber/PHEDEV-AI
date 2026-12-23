---
name: api-pagination
description: Api pagination (API Development) — use cursor on changing data.
category: API Development
keywords: pagination, cursor
aliases: api pagination, api, rest, http, endpoint, sse, openapi, thiet ke api
tools: pytest,ruff,npm-test
risk: medium
---

# Api pagination

## When to use
Use this skill for **API Development** tasks involving: pagination, cursor.

## Triage first
Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.

## Workflow
1. Use cursor on changing data.
2. Cap page size.
3. Return next token.

## Watch out
Offset skipping rows.

## Guardrails
Authorize per object, compare secrets in constant time, and enforce request size/rate limits.

## Verify
Insert while paging.

## Recommended tools
pytest,ruff,npm-test
