# Checklist — Manifest sdk levels

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: compile success assumed safe

## Implementation
- [ ] read both levels
- [ ] map behaviour changes
- [ ] guard newer APIs

## Safety & Verification
- [ ] Guardrail respected: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- [ ] Verify: run on minSdk
- [ ] Tools/checks recorded: phedev analyze
