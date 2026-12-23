# Checklist — Git commit hygiene

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: committing secrets

## Implementation
- [ ] review the staged diff
- [ ] explain why
- [ ] exclude generated files

## Safety & Verification
- [ ] Guardrail respected: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- [ ] Verify: git diff --cached reviewed
- [ ] Tools/checks recorded: search,pytest
