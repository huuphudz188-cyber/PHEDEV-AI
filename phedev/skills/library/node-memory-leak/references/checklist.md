# Checklist — Node memory leak

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: listeners added per request

## Implementation
- [ ] take heap snapshots
- [ ] compare retained objects
- [ ] bound caches

## Safety & Verification
- [ ] Guardrail respected: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- [ ] Verify: memory plateaus under load
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build,pnpm-test
