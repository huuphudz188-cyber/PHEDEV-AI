---
name: api-streaming-sse
description: Api streaming sse (API Development) — frame events with blank lines.
category: API Development
keywords: sse, server sent events, streaming api
aliases: api streaming sse, api, rest, http, endpoint, openapi, thiet ke api
tools: pytest,ruff,npm-test
risk: medium
---

# Api streaming sse

## When to use
Use this skill for **API Development** tasks involving: sse, server sent events, streaming api.

## Triage first
Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.

## Workflow
1. Frame events with blank lines.
2. Handle disconnects.
3. Send a terminal event.

## Watch out
Proxy buffering.

## Guardrails
Authorize per object, compare secrets in constant time, and enforce request size/rate limits.

## Verify
Client cancels mid-stream.

## Recommended tools
pytest,ruff,npm-test
