# Checklist — Jadx navigation

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: reflection hiding edges

## Implementation
- [ ] start from manifest components
- [ ] follow callers
- [ ] search string constants

## Safety & Verification
- [ ] Guardrail respected: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- [ ] Verify: trace ends at an entry point
- [ ] Tools/checks recorded: phedev analyze --jadx
