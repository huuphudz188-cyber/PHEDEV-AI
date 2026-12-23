# Task Prompt — Smali invoke types

Apply the **Smali invoke types** (Smali) skill to: {task}

## Required discipline
- Triage: Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.
- Primary pitfall to check first: interface versus virtual confusion.
- Guardrail: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- Tools to prefer: find_symbols,search

## Steps
1. Identify invoke kind.
2. Read the descriptor.
3. Map arguments to registers.

## Done criteria
Descriptor matches target.
