# Checklist — Debug bisect

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: flaky test misleading bisect

## Implementation
- [ ] define a pass-fail script
- [ ] bisect history
- [ ] inspect the culprit diff

## Safety & Verification
- [ ] Guardrail respected: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- [ ] Verify: revert proves cause
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile
