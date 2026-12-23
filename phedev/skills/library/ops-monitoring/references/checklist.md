# Checklist — Ops monitoring

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: logging secrets

## Implementation
- [ ] expose health
- [ ] log with levels and rotation
- [ ] alert on symptoms

## Safety & Verification
- [ ] Guardrail respected: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- [ ] Verify: induced failure is visible
- [ ] Tools/checks recorded: compile,pip-check
