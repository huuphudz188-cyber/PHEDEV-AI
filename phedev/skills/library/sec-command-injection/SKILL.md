---
name: sec-command-injection
description: Sec command injection (Security Auditing) — pass argument arrays.
category: Security Auditing
keywords: command injection, subprocess security
aliases: sec command injection, security, audit, bao mat, kiem tra bao mat, lo hong, cve, injection
tools: search,find_symbols,ruff
risk: high
---

# Sec command injection

## When to use
Use this skill for **Security Auditing** tasks involving: command injection, subprocess security.

## Triage first
Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.

## Workflow
1. Pass argument arrays.
2. Allow-list commands.
3. Avoid shells.

## Watch out
Leading dash arguments.

## Guardrails
Audit only authorized targets; never print live secrets or bypass security controls.

## Verify
Metacharacter tests.

## Recommended tools
search,find_symbols,ruff
