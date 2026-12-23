# Checklist — Cpp undefined behavior

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: works in debug, breaks in release

## Implementation
- [ ] compile with warnings and UBSan
- [ ] check signed overflow and aliasing
- [ ] initialise all members

## Safety & Verification
- [ ] Guardrail respected: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- [ ] Verify: UBSan reports nothing
- [ ] Tools/checks recorded: cmake-build,ctest
