# Checklist — Smali control flow

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: inverted branch meaning

## Implementation
- [ ] label basic blocks
- [ ] follow try-catch ranges
- [ ] reconstruct conditions

## Safety & Verification
- [ ] Guardrail respected: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- [ ] Verify: pseudocode covers all paths
- [ ] Tools/checks recorded: find_symbols,search
