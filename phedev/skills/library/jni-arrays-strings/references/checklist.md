# Checklist — Jni arrays strings

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: modified UTF-8 differs from UTF-8

## Implementation
- [ ] check null and length
- [ ] release every acquired pointer
- [ ] use region copies for small data

## Safety & Verification
- [ ] Guardrail respected: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- [ ] Verify: test non-BMP characters
- [ ] Tools/checks recorded: cmake-build,gradle-build
