# Checklist — Ops termux

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: assuming glibc wheels exist

## Implementation
- [ ] install with pkg
- [ ] use wake lock for long runs
- [ ] expect background killing

## Safety & Verification
- [ ] Guardrail respected: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- [ ] Verify: fresh Termux install
- [ ] Tools/checks recorded: compile,pip-check
