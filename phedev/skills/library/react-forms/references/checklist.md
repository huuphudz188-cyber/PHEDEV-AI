# Checklist — React forms

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: switching controlledness

## Implementation
- [ ] choose controlled or uncontrolled
- [ ] validate on submit and server
- [ ] disable double submit

## Safety & Verification
- [ ] Guardrail respected: Keep render pure; abort stale fetches and avoid index keys on reorderable lists.
- [ ] Verify: test keyboard submit
- [ ] Tools/checks recorded: npm-test,npm-build,npm-lint,tsc
