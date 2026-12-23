---
name: docs-comments
description: Docs comments (Documentation) — explain intent and invariants.
category: Documentation
keywords: docstring, code comments
aliases: docs comments, docs, documentation, readme, tai lieu, comment, adr
tools: search,read_file
risk: low
---

# Docs comments

## When to use
Use this skill for **Documentation** tasks involving: docstring, code comments.

## Triage first
Verify every command, path, flag, and API example against actual repository source code before writing.

## Workflow
1. Explain intent and invariants.
2. Remove stale text.
3. Document units.

## Watch out
Restating the code.

## Guardrails
Never document unverified commands or stale behavior; call out limitations clearly.

## Verify
Review against behaviour.

## Recommended tools
search,read_file
