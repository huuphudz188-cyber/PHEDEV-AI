---
name: api-auth
description: Api auth (API Development) — compare secrets in constant time.
category: API Development
keywords: api key, jwt, authentication
aliases: api auth, api, rest, http, endpoint, sse, openapi, thiet ke api
tools: pytest,ruff,npm-test
risk: medium
---

# Api auth

## When to use
Use this skill for **API Development** tasks involving: api key, jwt, authentication.

## Triage first
Trace request schema, auth middleware, status codes, error shape, pagination, and streaming termination.

## Workflow
1. Compare secrets in constant time.
2. Expire tokens.
3. Authorise per object.

## Watch out
Trusting client-supplied user ids.

## Guardrails
Authorize per object, compare secrets in constant time, and enforce request size/rate limits.

## Verify
Request another user's object.

## Recommended tools
pytest,ruff,npm-test
