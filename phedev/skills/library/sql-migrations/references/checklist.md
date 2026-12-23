# Checklist — Sql migrations

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: long table locks

## Implementation
- [ ] back up first
- [ ] make changes reversible or expand-contract
- [ ] batch large backfills

## Safety & Verification
- [ ] Guardrail respected: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- [ ] Verify: run on a copy of data
- [ ] Tools/checks recorded: pytest
