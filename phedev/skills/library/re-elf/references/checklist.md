# Checklist — Re elf

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: stripped symbol assumptions

## Implementation
- [ ] read headers and dynamic symbols
- [ ] map JNI exports
- [ ] note relocations

## Safety & Verification
- [ ] Guardrail respected: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- [ ] Verify: readelf output matches claims
- [ ] Tools/checks recorded: find_symbols,search
