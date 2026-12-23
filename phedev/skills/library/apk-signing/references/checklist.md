# Checklist — Apk signing

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: trusting META-INF alone

## Implementation
- [ ] verify with apksigner
- [ ] record certificate digest
- [ ] note schemes present

## Safety & Verification
- [ ] Guardrail respected: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- [ ] Verify: apksigner verify output
- [ ] Tools/checks recorded: phedev analyze
