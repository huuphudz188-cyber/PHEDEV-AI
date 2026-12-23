# Checklist — Api rate limit

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: limits per process only in clusters

## Implementation
- [ ] choose key and window
- [ ] return Retry-After
- [ ] bound memory

## Safety & Verification
- [ ] Guardrail respected: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- [ ] Verify: burst test
- [ ] Tools/checks recorded: pytest,ruff,npm-test
