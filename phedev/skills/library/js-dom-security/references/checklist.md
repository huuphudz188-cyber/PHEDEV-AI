# Checklist — Js dom security

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: trusting URL fragments

## Implementation
- [ ] use textContent by default
- [ ] escape before templating
- [ ] set a CSP

## Safety & Verification
- [ ] Guardrail respected: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- [ ] Verify: inject markup strings
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build
