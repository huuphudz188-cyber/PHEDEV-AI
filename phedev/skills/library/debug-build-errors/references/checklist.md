# Checklist — Debug build errors

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: chasing cascading errors

## Implementation
- [ ] read the first error
- [ ] check versions and environment
- [ ] rebuild clean once

## Safety & Verification
- [ ] Guardrail respected: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- [ ] Verify: clean build passes
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile
