# Checklist — Test integration

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: mocking the thing under test

## Implementation
- [ ] use real components where cheap
- [ ] isolate state per test
- [ ] clean up

## Safety & Verification
- [ ] Guardrail respected: Never mock the code under test or report mock results as end-to-end real verification.
- [ ] Verify: runs from a clean checkout
- [ ] Tools/checks recorded: pytest,unittest,npm-test,cargo-test,go-test
