---
name: docs-api
description: Docs api (Documentation) — document parameters and errors.
category: Documentation
keywords: api documentation
aliases: docs api, docs, documentation, readme, tai lieu, comment, docstring, adr
tools: search,read_file
risk: low
---

# Docs api

## When to use
Use this skill for **Documentation** tasks involving: api documentation.

## Triage first
Verify every command, path, flag, and API example against actual repository source code before writing.

## Workflow
1. Document parameters and errors.
2. Give request examples.
3. Note auth.

## Watch out
Examples that drift.

## Guardrails
Never document unverified commands or stale behavior; call out limitations clearly.

## Verify
Examples execute.

## Recommended tools
search,read_file
