# Checklist — Jadx kotlin output

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: reading generated code as intent

## Implementation
- [ ] recognise synthetic classes
- [ ] follow coroutine state machines
- [ ] use metadata names carefully

## Safety & Verification
- [ ] Guardrail respected: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- [ ] Verify: behaviour confirmed in smali
- [ ] Tools/checks recorded: phedev analyze --jadx
