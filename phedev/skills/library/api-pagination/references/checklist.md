# Checklist — Api pagination

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: offset skipping rows

## Implementation
- [ ] use cursor on changing data
- [ ] cap page size
- [ ] return next token

## Safety & Verification
- [ ] Guardrail respected: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- [ ] Verify: insert while paging
- [ ] Tools/checks recorded: pytest,ruff,npm-test
