# Checklist — Smali registers

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: p0 is this in instance methods

## Implementation
- [ ] tell locals from parameters
- [ ] track wide pairs
- [ ] follow move-result

## Safety & Verification
- [ ] Guardrail respected: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- [ ] Verify: assembler verifies
- [ ] Tools/checks recorded: find_symbols,search
