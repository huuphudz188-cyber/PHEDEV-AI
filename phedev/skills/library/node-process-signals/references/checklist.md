# Checklist — Node process signals

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: hanging keep-alive sockets

## Implementation
- [ ] stop accepting connections
- [ ] drain with a deadline
- [ ] close pools

## Safety & Verification
- [ ] Guardrail respected: Validate env vars at startup, commit lockfiles, and never buffer unbounded untrusted streams in memory.
- [ ] Verify: send SIGTERM during a request
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build,pnpm-test
