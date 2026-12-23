---
name: re-elf
description: Re elf (Reverse Engineering) — read headers and dynamic symbols.
category: Reverse Engineering
keywords: elf, shared object, exported symbols
aliases: re elf, reverse engineering, re, dich nguoc, binary, obfuscated
tools: find_symbols,search
risk: high
---

# Re elf

## When to use
Use this skill for **Reverse Engineering** tasks involving: elf, shared object, exported symbols.

## Triage first
Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.

## Workflow
1. Read headers and dynamic symbols.
2. Map JNI exports.
3. Note relocations.

## Watch out
Stripped symbol assumptions.

## Guardrails
Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.

## Verify
Readelf output matches claims.

## Recommended tools
find_symbols,search
