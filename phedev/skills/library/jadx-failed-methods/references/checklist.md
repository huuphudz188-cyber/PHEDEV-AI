# Checklist — Jadx failed methods

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: filling gaps by guesswork

## Implementation
- [ ] read the fallback output
- [ ] check smali for that method
- [ ] do not invent the body

## Safety & Verification
- [ ] Guardrail respected: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- [ ] Verify: claims match smali
- [ ] Tools/checks recorded: phedev analyze --jadx
