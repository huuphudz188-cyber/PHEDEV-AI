# Checklist — Api openapi

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: docs drifting

## Implementation
- [ ] generate from code or spec consistently
- [ ] include error schemas
- [ ] version breaking changes

## Safety & Verification
- [ ] Guardrail respected: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- [ ] Verify: validate the spec in CI
- [ ] Tools/checks recorded: pytest,ruff,npm-test
