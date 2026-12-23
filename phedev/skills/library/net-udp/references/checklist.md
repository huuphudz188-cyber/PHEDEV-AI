# Checklist — Net udp

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: assuming delivery

## Implementation
- [ ] handle loss and reorder
- [ ] keep payload under MTU
- [ ] authenticate messages

## Safety & Verification
- [ ] Guardrail respected: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- [ ] Verify: inject drops
- [ ] Tools/checks recorded: pytest
