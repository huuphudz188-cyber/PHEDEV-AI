# Task Prompt — Re obfuscation reading

Apply the **Re obfuscation reading** (Reverse Engineering) skill to: {task}

## Required discipline
- Triage: Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.
- Primary pitfall to check first: guessing intent from one method.
- Guardrail: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- Tools to prefer: find_symbols,search

## Steps
1. Anchor on framework calls.
2. Rename as evidence grows.
3. Use mapping files if owned.

## Done criteria
Call graph supports the name.
