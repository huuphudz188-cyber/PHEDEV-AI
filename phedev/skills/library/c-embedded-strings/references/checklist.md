# Checklist — C embedded strings

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: off-by-one for the NUL byte

## Implementation
- [ ] track buffer capacity
- [ ] use snprintf and check its return
- [ ] validate terminators

## Safety & Verification
- [ ] Guardrail respected: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- [ ] Verify: test maximum and maximum plus one
- [ ] Tools/checks recorded: cmake-build,ctest
