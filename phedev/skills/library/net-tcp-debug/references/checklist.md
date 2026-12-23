# Checklist — Net tcp debug

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: assuming one recv returns one message

## Implementation
- [ ] distinguish refused from timeout
- [ ] check listener and firewall
- [ ] capture on your own host

## Safety & Verification
- [ ] Guardrail respected: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- [ ] Verify: ss shows the listener
- [ ] Tools/checks recorded: pytest
