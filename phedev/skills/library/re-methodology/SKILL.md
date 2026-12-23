---
name: re-methodology
description: Re methodology (Reverse Engineering) — confirm authorisation.
category: Reverse Engineering
keywords: reverse engineering, reversing
aliases: re methodology, re, dich nguoc, binary, elf, obfuscated
tools: find_symbols,search
risk: high
---

# Re methodology

## When to use
Use this skill for **Reverse Engineering** tasks involving: reverse engineering, reversing.

## Triage first
Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.

## Workflow
1. Confirm authorisation.
2. Start from strings and imports.
3. Keep a hypothesis log.

## Watch out
Treating decompiler names as truth.

## Guardrails
Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.

## Verify
Each claim cites an address or line.

## Recommended tools
find_symbols,search
