# Checklist — Sql injection review

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: ORM raw fragments

## Implementation
- [ ] trace input to query strings
- [ ] bind values
- [ ] allow-list identifiers

## Safety & Verification
- [ ] Guardrail respected: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- [ ] Verify: payload tests
- [ ] Tools/checks recorded: pytest
