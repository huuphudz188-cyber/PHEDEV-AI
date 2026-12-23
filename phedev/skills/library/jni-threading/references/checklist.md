# Checklist — Jni threading

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: FindClass using system loader on native threads

## Implementation
- [ ] cache JavaVM not JNIEnv
- [ ] attach native threads
- [ ] detach before exit

## Safety & Verification
- [ ] Guardrail respected: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- [ ] Verify: callback from a new thread
- [ ] Tools/checks recorded: cmake-build,gradle-build
