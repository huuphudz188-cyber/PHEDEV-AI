# Checklist — Php transactions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: double spend on concurrent requests

## Implementation
- [ ] use a transaction with row locks
- [ ] make operations idempotent
- [ ] store money as integers

## Safety & Verification
- [ ] Guardrail respected: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- [ ] Verify: fire parallel requests
- [ ] Tools/checks recorded: php-lint
