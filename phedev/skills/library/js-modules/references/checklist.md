# Checklist — Js modules

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: require of an ESM-only package

## Implementation
- [ ] check package type
- [ ] use one module system
- [ ] read the exports map

## Safety & Verification
- [ ] Guardrail respected: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- [ ] Verify: run with the target Node version
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build
