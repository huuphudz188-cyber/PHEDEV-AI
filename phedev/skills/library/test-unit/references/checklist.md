# Checklist — Test unit

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: asserting implementation details

## Implementation
- [ ] test behaviour through public API
- [ ] cover boundaries
- [ ] keep tests independent

## Safety & Verification
- [ ] Guardrail respected: Never mock the code under test or report mock results as end-to-end real verification.
- [ ] Verify: test fails when code is broken
- [ ] Tools/checks recorded: pytest,unittest,npm-test,cargo-test,go-test
