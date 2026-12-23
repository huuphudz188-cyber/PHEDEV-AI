# Checklist — Manifest exported

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: implicit export via intent filter on old targets

## Implementation
- [ ] list exported components
- [ ] check permission guards
- [ ] review intent input handling

## Safety & Verification
- [ ] Guardrail respected: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- [ ] Verify: adb launch on a test device
- [ ] Tools/checks recorded: phedev analyze
