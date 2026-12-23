# Checklist — Test mocking

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: mocks reported as real verification

## Implementation
- [ ] mock only external boundaries
- [ ] assert meaningful calls
- [ ] keep a real smoke test

## Safety & Verification
- [ ] Guardrail respected: Never mock the code under test or report mock results as end-to-end real verification.
- [ ] Verify: label mock and real suites
- [ ] Tools/checks recorded: pytest,unittest,npm-test,cargo-test,go-test
