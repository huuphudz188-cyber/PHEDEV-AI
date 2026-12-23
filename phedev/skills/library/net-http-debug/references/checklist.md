# Checklist — Net http debug

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: fixing CORS on the client

## Implementation
- [ ] inspect request and response headers
- [ ] reproduce with curl
- [ ] check preflight

## Safety & Verification
- [ ] Guardrail respected: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- [ ] Verify: browser and curl agree
- [ ] Tools/checks recorded: pytest
