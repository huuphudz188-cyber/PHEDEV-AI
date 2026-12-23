# Checklist — Ts generics

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: unsafe defaults to any

## Implementation
- [ ] constrain type parameters
- [ ] let inference work
- [ ] avoid needless generics

## Safety & Verification
- [ ] Guardrail respected: Prefer unknown + runtime validation over any or unsafe type assertions.
- [ ] Verify: type-level tests
- [ ] Tools/checks recorded: tsc,npm-test,npm-lint,npm-build
