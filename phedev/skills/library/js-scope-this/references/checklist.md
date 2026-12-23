# Checklist — Js scope this

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: stale closures in handlers

## Implementation
- [ ] use arrows for callbacks
- [ ] bind methods passed around
- [ ] prefer const

## Safety & Verification
- [ ] Guardrail respected: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- [ ] Verify: test the callback detached
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build
