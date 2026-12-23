---
name: re-protocol-analysis
description: Re protocol analysis (Reverse Engineering) — capture only your own traffic.
category: Reverse Engineering
keywords: own protocol, protocol analysis
aliases: re protocol analysis, reverse engineering, re, dich nguoc, binary, elf, obfuscated
tools: find_symbols,search
risk: high
---

# Re protocol analysis

## When to use
Use this skill for **Reverse Engineering** tasks involving: own protocol, protocol analysis.

## Triage first
Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.

## Workflow
1. Capture only your own traffic.
2. Label fields from code evidence.
3. Test against known vectors.

## Watch out
Guessing keys or algorithms.

## Guardrails
Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.

## Verify
Round-trip known samples.

## Recommended tools
find_symbols,search
