# Task Prompt — Smali fields types

Apply the **Smali fields types** (Smali) skill to: {task}

## Required discipline
- Triage: Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.
- Primary pitfall to check first: array notation misread.
- Guardrail: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- Tools to prefer: find_symbols,search

## Steps
1. Decode descriptors.
2. Distinguish static and instance.
3. Follow initialisers.

## Done criteria
Matches decompiled view.
