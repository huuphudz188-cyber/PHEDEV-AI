# Checklist — Cpp binary parsing

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: casting a buffer to a struct

## Implementation
- [ ] check length before each read
- [ ] decode bytes explicitly by endianness
- [ ] reject trailing garbage if the format forbids it

## Safety & Verification
- [ ] Guardrail respected: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- [ ] Verify: fuzz with truncated inputs
- [ ] Tools/checks recorded: cmake-build,ctest
