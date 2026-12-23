# Checklist — Debug logs

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: fixing the last symptom

## Implementation
- [ ] find the first anomaly
- [ ] correlate timestamps
- [ ] add targeted context

## Safety & Verification
- [ ] Guardrail respected: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- [ ] Verify: log shows corrected path
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile
