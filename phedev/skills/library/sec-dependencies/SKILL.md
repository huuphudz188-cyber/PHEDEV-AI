---
name: sec-dependencies
description: Sec dependencies (Security Auditing) — inventory versions.
category: Security Auditing
keywords: vulnerable dependency, cve
aliases: sec dependencies, security, audit, bao mat, kiem tra bao mat, lo hong, injection
tools: search,find_symbols,ruff
risk: high
---

# Sec dependencies

## When to use
Use this skill for **Security Auditing** tasks involving: vulnerable dependency, cve.

## Triage first
Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.

## Workflow
1. Inventory versions.
2. Check advisories.
3. Judge reachability.

## Watch out
Upgrading without tests.

## Guardrails
Audit only authorized targets; never print live secrets or bypass security controls.

## Verify
Advisory no longer applies.

## Recommended tools
search,find_symbols,ruff
