# Checklist — Test fuzzing

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: no size limits

## Implementation
- [ ] define invariants
- [ ] generate malformed input
- [ ] save failing seeds

## Safety & Verification
- [ ] Guardrail respected: Never mock the code under test or report mock results as end-to-end real verification.
- [ ] Verify: crash reproduces from the seed
- [ ] Tools/checks recorded: pytest,unittest,npm-test,cargo-test,go-test
