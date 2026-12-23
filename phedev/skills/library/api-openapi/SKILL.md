---
name: api-openapi
description: Api openapi (API Development) — generate from code or spec consistently.
category: API Development
keywords: openapi, swagger
aliases: api openapi, api, rest, http, endpoint, sse, thiet ke api
tools: pytest,ruff,npm-test
risk: medium
---

# Api openapi

## When to use
Use this skill for **API Development** tasks involving: openapi, swagger.

## Triage first
Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.

## Workflow
1. Generate from code or spec consistently.
2. Include error schemas.
3. Version breaking changes.

## Watch out
Docs drifting.

## Guardrails
Authorize per object, compare secrets in constant time, and enforce request size/rate limits.

## Verify
Validate the spec in CI.

## Recommended tools
pytest,ruff,npm-test
