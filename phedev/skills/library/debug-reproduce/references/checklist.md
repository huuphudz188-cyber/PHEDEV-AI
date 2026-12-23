# Checklist — Debug reproduce

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: changing code before reproducing

## Implementation
- [ ] record exact inputs and versions
- [ ] shrink the case
- [ ] fix randomness seeds

## Safety & Verification
- [ ] Guardrail respected: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- [ ] Verify: fails reliably before the fix
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile
