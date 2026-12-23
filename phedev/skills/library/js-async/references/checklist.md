# Checklist — Js async

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: forEach with async callbacks

## Implementation
- [ ] await or return every promise
- [ ] use allSettled where partial failure is fine
- [ ] add abort signals

## Safety & Verification
- [ ] Guardrail respected: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- [ ] Verify: rejection test
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build
