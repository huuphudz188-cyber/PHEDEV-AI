# Checklist — Api rest design

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: 200 responses carrying errors

## Implementation
- [ ] name resources
- [ ] use correct status codes
- [ ] document error shape

## Safety & Verification
- [ ] Guardrail respected: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- [ ] Verify: contract tests
- [ ] Tools/checks recorded: pytest,ruff,npm-test
