# Checklist — Cpp memory safety

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: dangling string_view or iterator

## Implementation
- [ ] build with AddressSanitizer
- [ ] express ownership with smart pointers
- [ ] check every size computation

## Safety & Verification
- [ ] Guardrail respected: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- [ ] Verify: sanitizer run is clean
- [ ] Tools/checks recorded: cmake-build,ctest
