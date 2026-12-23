# Checklist — Js dates

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: parsing date-only strings as UTC unknowingly

## Implementation
- [ ] store UTC instants
- [ ] format at the edge
- [ ] test DST boundaries

## Safety & Verification
- [ ] Guardrail respected: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- [ ] Verify: tests in two time zones
- [ ] Tools/checks recorded: npm-test,npm-lint,npm-build
