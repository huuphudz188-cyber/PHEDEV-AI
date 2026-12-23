# Checklist — Git recovery

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: running gc too early

## Implementation
- [ ] stop writing
- [ ] find the hash in reflog
- [ ] branch from it

## Safety & Verification
- [ ] Guardrail respected: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- [ ] Verify: recovered files match
- [ ] Tools/checks recorded: search,pytest
