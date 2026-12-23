# Checklist — Php errors

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: suppression operator hiding causes

## Implementation
- [ ] read the server error log
- [ ] disable display_errors in production
- [ ] fix the first fatal

## Safety & Verification
- [ ] Guardrail respected: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- [ ] Verify: request returns 200 with a clean log
- [ ] Tools/checks recorded: php-lint
