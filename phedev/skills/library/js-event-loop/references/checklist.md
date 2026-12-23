# Checklist — Js event loop

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: microtask starvation

## Implementation
- [ ] find synchronous hot paths
- [ ] chunk or use workers
- [ ] stream large data

## Safety & Verification
- [ ] Guardrail respected: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- [ ] Verify: measure event loop delay
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build
