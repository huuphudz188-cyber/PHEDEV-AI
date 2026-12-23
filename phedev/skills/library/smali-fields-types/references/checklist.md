# Checklist — Smali fields types

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: array notation misread

## Implementation
- [ ] decode descriptors
- [ ] distinguish static and instance
- [ ] follow initialisers

## Safety & Verification
- [ ] Guardrail respected: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- [ ] Verify: matches decompiled view
- [ ] Tools/checks recorded: find_symbols,search
