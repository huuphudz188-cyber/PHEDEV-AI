# Checklist — Jadx resources

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: missing split resources

## Implementation
- [ ] map R ids to names
- [ ] follow layouts to handlers
- [ ] check raw assets

## Safety & Verification
- [ ] Guardrail respected: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- [ ] Verify: ids resolve
- [ ] Tools/checks recorded: phedev analyze --jadx
