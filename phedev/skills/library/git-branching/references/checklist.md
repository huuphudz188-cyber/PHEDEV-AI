# Checklist — Git branching

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: force pushing shared branches

## Implementation
- [ ] branch per change
- [ ] keep commits focused
- [ ] rebase only unshared work

## Safety & Verification
- [ ] Guardrail respected: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- [ ] Verify: history builds at each commit
- [ ] Tools/checks recorded: search,pytest
