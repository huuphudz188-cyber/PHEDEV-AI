# Checklist — Test coverage

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: chasing a percentage

## Implementation
- [ ] measure branches
- [ ] target risky paths
- [ ] review uncovered errors

## Safety & Verification
- [ ] Guardrail respected: Never mock the code under test or report mock results as end-to-end real verification.
- [ ] Verify: new tests catch injected faults
- [ ] Tools/checks recorded: pytest,unittest,npm-test,cargo-test,go-test
