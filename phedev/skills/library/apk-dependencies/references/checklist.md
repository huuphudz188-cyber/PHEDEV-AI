# Checklist — Apk dependencies

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: obfuscated SDKs missed

## Implementation
- [ ] list packages and native libs
- [ ] match known SDK prefixes
- [ ] check versions when present

## Safety & Verification
- [ ] Guardrail respected: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- [ ] Verify: evidence per SDK
- [ ] Tools/checks recorded: phedev analyze
