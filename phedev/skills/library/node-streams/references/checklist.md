# Checklist — Node streams

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: buffering whole files

## Implementation
- [ ] use pipeline
- [ ] handle error events
- [ ] respect write return value

## Safety & Verification
- [ ] Guardrail respected: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- [ ] Verify: process a file larger than memory budget
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build,pnpm-test
