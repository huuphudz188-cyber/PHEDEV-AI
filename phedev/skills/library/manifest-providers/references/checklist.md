# Checklist — Manifest providers

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: root-path in provider paths

## Implementation
- [ ] check exported and grants
- [ ] restrict FileProvider paths
- [ ] parameterise queries

## Safety & Verification
- [ ] Guardrail respected: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- [ ] Verify: query from another app
- [ ] Tools/checks recorded: phedev analyze
