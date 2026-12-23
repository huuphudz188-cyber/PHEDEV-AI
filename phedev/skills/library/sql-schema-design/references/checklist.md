# Checklist — Sql schema design

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: storing lists in one column

## Implementation
- [ ] identify entities and keys
- [ ] add constraints
- [ ] choose types deliberately

## Safety & Verification
- [ ] Guardrail respected: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- [ ] Verify: invalid rows are rejected
- [ ] Tools/checks recorded: pytest
