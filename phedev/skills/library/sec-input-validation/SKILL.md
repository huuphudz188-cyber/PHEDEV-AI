---
name: sec-input-validation
description: Sec input validation (Security Auditing) — list entry points.
category: Security Auditing
keywords: input validation, untrusted input
aliases: sec input validation, security, audit, bao mat, kiem tra bao mat, lo hong, cve, injection
tools: search,find_symbols,ruff
risk: high
---

# Sec input validation

## When to use
Use this skill for **Security Auditing** tasks involving: input validation, untrusted input.

## Triage first
Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.

## Workflow
1. List entry points.
2. Validate type, size and range.
3. Reject rather than repair.

## Watch out
Validation only in the client.

## Guardrails
Audit only authorized targets; never print live secrets or bypass security controls.

## Verify
Malformed input tests.

## Recommended tools
search,find_symbols,ruff
