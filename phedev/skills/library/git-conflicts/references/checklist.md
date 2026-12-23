# Checklist — Git conflicts

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: leaving conflict markers

## Implementation
- [ ] understand both sides
- [ ] resolve by intent
- [ ] run tests after

## Safety & Verification
- [ ] Guardrail respected: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- [ ] Verify: search for markers and test
- [ ] Tools/checks recorded: search,pytest
