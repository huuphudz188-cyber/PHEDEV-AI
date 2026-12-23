# Checklist — Sqlite usage

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: sharing a connection unsafely across threads

## Implementation
- [ ] use WAL for concurrency
- [ ] set busy timeout
- [ ] keep writes short

## Safety & Verification
- [ ] Guardrail respected: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- [ ] Verify: parallel writers succeed
- [ ] Tools/checks recorded: pytest
