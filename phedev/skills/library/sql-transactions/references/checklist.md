# Checklist — Sql transactions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: network calls inside transactions

## Implementation
- [ ] keep transactions short
- [ ] lock in a consistent order
- [ ] retry serialization failures

## Safety & Verification
- [ ] Guardrail respected: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- [ ] Verify: concurrent test
- [ ] Tools/checks recorded: pytest
