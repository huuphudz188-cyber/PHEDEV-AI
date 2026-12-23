# Checklist — Smali own patching

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: verifier errors on device

## Implementation
- [ ] patch only apps you own
- [ ] keep register counts valid
- [ ] rebuild and sign with your key

## Safety & Verification
- [ ] Guardrail respected: Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.
- [ ] Verify: app starts and logs are clean
- [ ] Tools/checks recorded: find_symbols,search
