# Checklist — Manifest deeplinks

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: trusting link parameters

## Implementation
- [ ] list schemes and hosts
- [ ] validate parameters
- [ ] check autoVerify

## Safety & Verification
- [ ] Guardrail respected: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- [ ] Verify: send malformed links
- [ ] Tools/checks recorded: phedev analyze
