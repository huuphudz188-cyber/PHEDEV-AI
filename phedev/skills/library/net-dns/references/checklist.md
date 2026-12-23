# Checklist — Net dns

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: stale caches

## Implementation
- [ ] query the authoritative server
- [ ] check record type and TTL
- [ ] compare resolvers

## Safety & Verification
- [ ] Guardrail respected: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- [ ] Verify: dig from two networks
- [ ] Tools/checks recorded: pytest
