# Checklist — Api auth

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: trusting client-supplied user ids

## Implementation
- [ ] compare secrets in constant time
- [ ] expire tokens
- [ ] authorise per object

## Safety & Verification
- [ ] Guardrail respected: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- [ ] Verify: request another user's object
- [ ] Tools/checks recorded: pytest,ruff,npm-test
