# Checklist — Sql query plan

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: indexing without measuring

## Implementation
- [ ] read the actual plan
- [ ] find row estimate errors
- [ ] index to match filter and sort

## Safety & Verification
- [ ] Guardrail respected: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- [ ] Verify: compare timing and plan
- [ ] Tools/checks recorded: pytest
