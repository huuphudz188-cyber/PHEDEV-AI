# Checklist — Ops ci

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: secrets in forked PR runs

## Implementation
- [ ] cache safely
- [ ] pin actions
- [ ] fail on errors

## Safety & Verification
- [ ] Guardrail respected: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- [ ] Verify: pipeline runs from scratch
- [ ] Tools/checks recorded: compile,pip-check
