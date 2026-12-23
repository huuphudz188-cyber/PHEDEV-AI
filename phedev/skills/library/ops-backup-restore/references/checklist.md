# Checklist — Ops backup restore

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: untested backups

## Implementation
- [ ] define what and how often
- [ ] verify integrity
- [ ] practise restore

## Safety & Verification
- [ ] Guardrail respected: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- [ ] Verify: restore into an empty directory
- [ ] Tools/checks recorded: compile,pip-check
