# Checklist — React hooks

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: effects used for event logic

## Implementation
- [ ] list real dependencies
- [ ] return cleanup
- [ ] derive instead of syncing state

## Safety & Verification
- [ ] Guardrail respected: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- [ ] Verify: StrictMode double mount behaves
- [ ] Tools/checks recorded: npm-test,npm-build,npm-lint,tsc
