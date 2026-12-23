# Checklist — Ts discriminated unions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: optional fields modelling states

## Implementation
- [ ] add a literal tag
- [ ] switch exhaustively
- [ ] use never for missed cases

## Safety & Verification
- [ ] Guardrail respected: Prefer unknown + runtime validation over any or unsafe type assertions.
- [ ] Verify: adding a variant breaks compile
- [ ] Tools/checks recorded: tsc,npm-test,npm-lint,npm-build
