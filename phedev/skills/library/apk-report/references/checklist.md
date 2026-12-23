# Checklist — Apk report

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: heuristics reported as bugs

## Implementation
- [ ] state scope and hash
- [ ] rank findings by evidence
- [ ] list what was not checked

## Safety & Verification
- [ ] Guardrail respected: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- [ ] Verify: reader can reproduce each item
- [ ] Tools/checks recorded: phedev analyze
