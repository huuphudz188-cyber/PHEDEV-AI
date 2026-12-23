# Task Prompt — Smali own patching

Apply the **Smali own patching** (Smali) skill to: {task}

## Required discipline
- Triage: Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.
- Primary pitfall to check first: verifier errors on device.
- Guardrail: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- Tools to prefer: find_symbols,search

## Steps
1. Patch only apps you own.
2. Keep register counts valid.
3. Rebuild and sign with your key.

## Done criteria
App starts and logs are clean.
