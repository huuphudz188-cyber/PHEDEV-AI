# Checklist — Debug root cause

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: stopping at the trigger

## Implementation
- [ ] state hypotheses
- [ ] design a test that could refute each
- [ ] fix the cause

## Safety & Verification
- [ ] Guardrail respected: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- [ ] Verify: regression test added
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile
