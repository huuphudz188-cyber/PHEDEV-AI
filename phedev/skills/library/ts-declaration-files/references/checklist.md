# Checklist — Ts declaration files

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: declarations drifting from JS

## Implementation
- [ ] check for bundled types
- [ ] augment minimally
- [ ] publish types with the package

## Safety & Verification
- [ ] Guardrail respected: Prefer unknown + runtime validation over any or unsafe type assertions.
- [ ] Verify: compile a consumer sample
- [ ] Tools/checks recorded: tsc,npm-test,npm-lint,npm-build
