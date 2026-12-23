# Checklist — React data fetching

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: late response overwriting newer

## Implementation
- [ ] abort stale requests
- [ ] model loading and error
- [ ] cache by key

## Safety & Verification
- [ ] Guardrail respected: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- [ ] Verify: switch inputs quickly
- [ ] Tools/checks recorded: npm-test,npm-build,npm-lint,tsc
