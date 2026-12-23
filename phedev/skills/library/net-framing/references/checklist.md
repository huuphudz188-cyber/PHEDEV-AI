# Checklist — Net framing

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: trusting the length field

## Implementation
- [ ] define length and limits
- [ ] buffer partial reads
- [ ] reset on violation

## Safety & Verification
- [ ] Guardrail respected: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- [ ] Verify: split and merged packet tests
- [ ] Tools/checks recorded: pytest
