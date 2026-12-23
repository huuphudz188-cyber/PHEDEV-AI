# Checklist — Jni signatures

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: obfuscation renaming native methods

## Implementation
- [ ] compare Java declaration with native symbol
- [ ] use extern C
- [ ] verify with javap -s

## Safety & Verification
- [ ] Guardrail respected: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- [ ] Verify: library loads and method resolves
- [ ] Tools/checks recorded: cmake-build,gradle-build
