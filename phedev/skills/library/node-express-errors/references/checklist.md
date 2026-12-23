# Checklist — Node express errors

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: headers sent twice

## Implementation
- [ ] add a final error handler
- [ ] forward async errors
- [ ] hide internals from clients

## Safety & Verification
- [ ] Guardrail respected: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- [ ] Verify: force a thrown error
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build,pnpm-test
