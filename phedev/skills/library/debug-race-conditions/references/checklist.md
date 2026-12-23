# Checklist — Debug race conditions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: sleep used as a fix

## Implementation
- [ ] map shared state
- [ ] capture thread dumps
- [ ] add deterministic synchronisation

## Safety & Verification
- [ ] Guardrail respected: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- [ ] Verify: repeat thousands of runs
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile
