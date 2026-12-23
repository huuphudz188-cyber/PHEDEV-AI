# Checklist — Smali invoke types

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: interface versus virtual confusion

## Implementation
- [ ] identify invoke kind
- [ ] read the descriptor
- [ ] map arguments to registers

## Safety & Verification
- [ ] Guardrail respected: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- [ ] Verify: descriptor matches target
- [ ] Tools/checks recorded: find_symbols,search
