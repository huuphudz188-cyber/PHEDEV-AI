# Checklist — Jni exceptions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: calling JNI with a pending exception

## Implementation
- [ ] check after each call that can throw
- [ ] return immediately
- [ ] translate native errors to Java

## Safety & Verification
- [ ] Guardrail respected: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- [ ] Verify: run with CheckJNI
- [ ] Tools/checks recorded: cmake-build,gradle-build
