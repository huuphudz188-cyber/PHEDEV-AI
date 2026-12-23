# Checklist — Ts module resolution

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: compile works but runtime fails

## Implementation
- [ ] match tsconfig to runtime
- [ ] check paths aliases exist at runtime
- [ ] read --traceResolution

## Safety & Verification
- [ ] Guardrail respected: Prefer unknown + runtime validation over any or unsafe type assertions.
- [ ] Verify: execute the built output
- [ ] Tools/checks recorded: tsc,npm-test,npm-lint,npm-build
