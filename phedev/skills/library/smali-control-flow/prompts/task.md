# Task Prompt — Smali control flow

Apply the **Smali control flow** (Smali) skill to: {task}

## Required discipline
- Triage: Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.
- Primary pitfall to check first: inverted branch meaning.
- Guardrail: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- Tools to prefer: find_symbols,search

## Steps
1. Label basic blocks.
2. Follow try-catch ranges.
3. Reconstruct conditions.

## Done criteria
Pseudocode covers all paths.
