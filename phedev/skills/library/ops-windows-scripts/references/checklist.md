# Checklist — Ops windows scripts

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: execution policy blocking

## Implementation
- [ ] quote paths with spaces
- [ ] stop on errors
- [ ] avoid admin unless needed

## Safety & Verification
- [ ] Guardrail respected: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- [ ] Verify: run from another directory
- [ ] Tools/checks recorded: compile,pip-check
