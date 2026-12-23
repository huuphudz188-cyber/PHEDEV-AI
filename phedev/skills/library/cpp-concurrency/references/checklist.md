# Checklist — Cpp concurrency

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: condition wait without predicate

## Implementation
- [ ] list shared state
- [ ] use lock_guard and a fixed lock order
- [ ] join every thread

## Safety & Verification
- [ ] Guardrail respected: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- [ ] Verify: run under ThreadSanitizer
- [ ] Tools/checks recorded: cmake-build,ctest
