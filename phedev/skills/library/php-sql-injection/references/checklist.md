# Checklist — Php sql injection

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: concatenating ORDER BY input

## Implementation
- [ ] bind all values
- [ ] allow-list identifiers
- [ ] disable emulated prepares where possible

## Safety & Verification
- [ ] Guardrail respected: Bind all SQL parameters, validate real file MIME/content, regenerate session IDs, disable display_errors in prod.
- [ ] Verify: submit quote payloads in a test env
- [ ] Tools/checks recorded: php-lint
