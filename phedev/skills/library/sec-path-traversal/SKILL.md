---
name: sec-path-traversal
description: Sec path traversal (Security Auditing) — resolve then check containment.
category: Security Auditing
keywords: path traversal, zip slip
aliases: sec path traversal, security, audit, bao mat, kiem tra bao mat, lo hong, cve, injection
tools: search,find_symbols,ruff
risk: high
---

# Sec path traversal

## When to use
Use this skill for **Security Auditing** tasks involving: path traversal, zip slip.

## Triage first
Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.

## Workflow
1. Resolve then check containment.
2. Reject absolute and parent paths.
3. Handle symlinks.

## Watch out
Prefix string comparison.

## Guardrails
Audit only authorized targets; never print live secrets or bypass security controls.

## Verify
Traversal test cases.

## Recommended tools
search,find_symbols,ruff
