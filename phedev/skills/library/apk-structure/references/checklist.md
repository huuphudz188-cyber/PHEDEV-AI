# Checklist — Apk structure

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: analysing only the base split

## Implementation
- [ ] list entries
- [ ] identify dex, resources and native libs
- [ ] check split APKs

## Safety & Verification
- [ ] Guardrail respected: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- [ ] Verify: inventory matches the archive
- [ ] Tools/checks recorded: phedev analyze
