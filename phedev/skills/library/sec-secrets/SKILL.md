---
name: sec-secrets
description: Sec secrets (Security Auditing) — scan for known patterns.
category: Security Auditing
keywords: secret leak, hardcoded key
aliases: sec secrets, security, audit, bao mat, kiem tra bao mat, lo hong, cve, injection
tools: search,find_symbols,ruff
risk: high
---

# Sec secrets

## When to use
Use this skill for **Security Auditing** tasks involving: secret leak, hardcoded key.

## Triage first
Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.

## Workflow
1. Scan for known patterns.
2. Move to environment or vault.
3. Rotate exposed keys.

## Watch out
Deleting from HEAD only.

## Guardrails
Audit only authorized targets; never print live secrets or bypass security controls.

## Verify
Scanner is clean and key rotated.

## Recommended tools
search,find_symbols,ruff
