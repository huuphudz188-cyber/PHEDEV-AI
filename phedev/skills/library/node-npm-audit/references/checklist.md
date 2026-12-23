# Checklist — Node npm audit

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: forced major upgrades

## Implementation
- [ ] commit the lockfile
- [ ] use npm ci
- [ ] assess reachability before upgrading

## Safety & Verification
- [ ] Guardrail respected: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- [ ] Verify: tests pass after update
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build,pnpm-test
