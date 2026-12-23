# Checklist — Node env config

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: string false treated as true

## Implementation
- [ ] validate config at startup
- [ ] keep secrets out of git
- [ ] fail fast

## Safety & Verification
- [ ] Guardrail respected: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- [ ] Verify: start with missing variable
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build,pnpm-test
