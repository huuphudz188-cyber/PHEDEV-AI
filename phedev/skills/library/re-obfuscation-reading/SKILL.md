---
name: re-obfuscation-reading
description: Re obfuscation reading (Reverse Engineering) — anchor on framework calls.
category: Reverse Engineering
keywords: obfuscated, proguard, minified
aliases: re obfuscation reading, reverse engineering, re, dich nguoc, binary, elf
tools: find_symbols,search
risk: high
---

# Re obfuscation reading

## When to use
Use this skill for **Reverse Engineering** tasks involving: obfuscated, proguard, minified.

## Triage first
Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.

## Workflow
1. Anchor on framework calls.
2. Rename as evidence grows.
3. Use mapping files if owned.

## Watch out
Guessing intent from one method.

## Guardrails
Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.

## Verify
Call graph supports the name.

## Recommended tools
find_symbols,search
