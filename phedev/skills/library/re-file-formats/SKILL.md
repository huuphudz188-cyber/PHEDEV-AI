---
name: re-file-formats
description: Re file formats (Reverse Engineering) — compare several samples.
category: Reverse Engineering
keywords: unknown file format, magic bytes
aliases: re file formats, reverse engineering, re, dich nguoc, binary, elf, obfuscated
tools: find_symbols,search
risk: high
---

# Re file formats

## When to use
Use this skill for **Reverse Engineering** tasks involving: unknown file format, magic bytes.

## Triage first
Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.

## Workflow
1. Compare several samples.
2. Find lengths and offsets.
3. Write a parser that validates.

## Watch out
Overfitting one sample.

## Guardrails
Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.

## Verify
Parse unseen samples.

## Recommended tools
find_symbols,search
