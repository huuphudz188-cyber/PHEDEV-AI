# Checklist — Jadx cli

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: partial output treated as complete

## Implementation
- [ ] run with a fresh output dir
- [ ] record the version
- [ ] read the error summary

## Safety & Verification
- [ ] Guardrail respected: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- [ ] Verify: count sources and errors
- [ ] Tools/checks recorded: phedev analyze --jadx
