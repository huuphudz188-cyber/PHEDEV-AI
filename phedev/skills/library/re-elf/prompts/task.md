# Task Prompt — Re elf

Apply the **Re elf** (Reverse Engineering) skill to: {task}

## Required discipline
- Triage: Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.
- Primary pitfall to check first: stripped symbol assumptions.
- Guardrail: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- Tools to prefer: find_symbols,search

## Steps
1. Read headers and dynamic symbols.
2. Map JNI exports.
3. Note relocations.

## Done criteria
Readelf output matches claims.
