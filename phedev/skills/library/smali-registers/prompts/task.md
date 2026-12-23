# Task Prompt — Smali registers

Apply the **Smali registers** (Smali) skill to: {task}

## Required discipline
- Triage: Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.
- Primary pitfall to check first: p0 is this in instance methods.
- Guardrail: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- Tools to prefer: find_symbols,search

## Steps
1. Tell locals from parameters.
2. Track wide pairs.
3. Follow move-result.

## Done criteria
Assembler verifies.
