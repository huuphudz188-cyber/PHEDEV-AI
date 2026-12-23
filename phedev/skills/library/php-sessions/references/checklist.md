# Checklist — Php sessions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: session fixation

## Implementation
- [ ] regenerate id on login
- [ ] set cookie flags
- [ ] verify a CSRF token

## Safety & Verification
- [ ] Guardrail respected: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- [ ] Verify: replay an old session id
- [ ] Tools/checks recorded: php-lint
