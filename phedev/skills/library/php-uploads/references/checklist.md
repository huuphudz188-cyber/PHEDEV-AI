# Checklist — Php uploads

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: trusting the client MIME type

## Implementation
- [ ] check size and real type
- [ ] generate server file names
- [ ] store outside web root

## Safety & Verification
- [ ] Guardrail respected: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- [ ] Verify: upload a script file and confirm rejection
- [ ] Tools/checks recorded: php-lint
