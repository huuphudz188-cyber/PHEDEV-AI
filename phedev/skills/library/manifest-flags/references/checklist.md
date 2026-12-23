# Checklist — Manifest flags

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: inspecting the debug variant

## Implementation
- [ ] check release build manifest
- [ ] review backup rules
- [ ] disable debug flags

## Safety & Verification
- [ ] Guardrail respected: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- [ ] Verify: merged manifest confirms
- [ ] Tools/checks recorded: phedev analyze
