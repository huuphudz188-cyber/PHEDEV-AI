# Checklist — React rendering

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: index keys on reorderable lists

## Implementation
- [ ] profile first
- [ ] move state down
- [ ] use stable keys

## Safety & Verification
- [ ] Guardrail respected: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- [ ] Verify: profiler shows fewer commits
- [ ] Tools/checks recorded: npm-test,npm-build,npm-lint,tsc
