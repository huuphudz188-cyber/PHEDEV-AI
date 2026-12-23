# Checklist — Net tls

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: missing intermediate

## Implementation
- [ ] check chain, name and dates
- [ ] fix the trust store
- [ ] never disable verification

## Safety & Verification
- [ ] Guardrail respected: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- [ ] Verify: openssl s_client verifies
- [ ] Tools/checks recorded: pytest
