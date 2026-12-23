# Task Prompt — Re protocol analysis

Apply the **Re protocol analysis** (Reverse Engineering) skill to: {task}

## Required discipline
- Triage: Start from magic bytes, headers, strings, imports, and exported symbols; maintain a fact vs hypothesis log.
- Primary pitfall to check first: guessing keys or algorithms.
- Guardrail: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- Tools to prefer: find_symbols,search

## Steps
1. Capture only your own traffic.
2. Label fields from code evidence.
3. Test against known vectors.

## Done criteria
Round-trip known samples.
