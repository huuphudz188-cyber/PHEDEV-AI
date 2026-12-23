# Checklist — Apk network config

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: ignoring per-domain rules

## Implementation
- [ ] read manifest flag and XML config
- [ ] check trust anchors
- [ ] note debug overrides

## Safety & Verification
- [ ] Guardrail respected: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- [ ] Verify: resolved policy per domain
- [ ] Tools/checks recorded: phedev analyze
