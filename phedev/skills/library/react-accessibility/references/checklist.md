# Checklist — React accessibility

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: clickable divs

## Implementation
- [ ] use semantic elements
- [ ] label controls
- [ ] manage focus in dialogs

## Safety & Verification
- [ ] Guardrail respected: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- [ ] Verify: keyboard-only walkthrough
- [ ] Tools/checks recorded: npm-test,npm-build,npm-lint,tsc
