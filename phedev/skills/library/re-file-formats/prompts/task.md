# Task Prompt — Re file formats

Apply the **Re file formats** (Reverse Engineering) skill to: {task}

## Required discipline
- Triage: Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.
- Primary pitfall to check first: overfitting one sample.
- Guardrail: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- Tools to prefer: find_symbols,search

## Steps
1. Compare several samples.
2. Find lengths and offsets.
3. Write a parser that validates.

## Done criteria
Parse unseen samples.
