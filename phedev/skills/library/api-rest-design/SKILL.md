---
name: api-rest-design
description: Api rest design (API Development) — name resources.
category: API Development
keywords: rest api, endpoint design
aliases: api rest design, api, rest, http, endpoint, sse, openapi, thiet ke api
tools: pytest,ruff,npm-test
risk: medium
---

# Api rest design

## When to use
Use this skill for **API Development** tasks involving: rest api, endpoint design.

## Triage first
Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.

## Workflow
1. Name resources.
2. Use correct status codes.
3. Document error shape.

## Watch out
200 responses carrying errors.

## Guardrails
Authorize per object, compare secrets in constant time, and enforce request size/rate limits.

## Verify
Contract tests.

## Recommended tools
pytest,ruff,npm-test
