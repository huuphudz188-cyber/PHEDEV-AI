# Checklist — Git pr review

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: reviewing style only

## Implementation
- [ ] read the description
- [ ] check tests and risk
- [ ] comment with concrete cases

## Safety & Verification
- [ ] Guardrail respected: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- [ ] Verify: claimed behaviour verified
- [ ] Tools/checks recorded: search,pytest
