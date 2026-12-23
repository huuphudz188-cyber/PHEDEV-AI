---
name: sec-threat-model
description: Sec threat model (Security Auditing) — draw data flows.
category: Security Auditing
keywords: threat model, attack surface
aliases: sec threat model, security, audit, bao mat, kiem tra bao mat, lo hong, cve, injection
tools: search,find_symbols,ruff
risk: high
---

# Sec threat model

## When to use
Use this skill for **Security Auditing** tasks involving: threat model, attack surface.

## Triage first
Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.

## Workflow
1. Draw data flows.
2. Mark trust boundaries.
3. Rank threats and mitigations.

## Watch out
Ignoring local attackers.

## Guardrails
Audit only authorized targets; never print live secrets or bypass security controls.

## Verify
Each threat has an owner.

## Recommended tools
search,find_symbols,ruff
