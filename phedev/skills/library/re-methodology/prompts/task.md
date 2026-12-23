# Task Prompt — Re methodology

Apply the **Re methodology** (Reverse Engineering) skill to: {task}

## Required discipline
- Triage: Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.
- Primary pitfall to check first: treating decompiler names as truth.
- Guardrail: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- Tools to prefer: find_symbols,search

## Steps
1. Confirm authorisation.
2. Start from strings and imports.
3. Keep a hypothesis log.

## Done criteria
Each claim cites an address or line.
