# Checklist — Ts strict types

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: casting instead of validating

## Implementation
- [ ] enable strict
- [ ] replace any with unknown and narrow
- [ ] type external data with validators

## Safety & Verification
- [ ] Guardrail respected: Prefer unknown + runtime validation over any or unsafe type assertions.
- [ ] Verify: tsc --noEmit passes
- [ ] Tools/checks recorded: tsc,npm-test,npm-lint,npm-build
