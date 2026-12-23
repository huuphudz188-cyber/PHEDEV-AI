# Checklist — Cpp cmake

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: wrong link order or missing definition

## Implementation
- [ ] use target-based commands
- [ ] read the first undefined symbol
- [ ] separate debug and release builds

## Safety & Verification
- [ ] Guardrail respected: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- [ ] Verify: configure from an empty build directory
- [ ] Tools/checks recorded: cmake-build,ctest
