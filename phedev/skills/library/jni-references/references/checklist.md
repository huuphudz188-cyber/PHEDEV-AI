# Checklist — Jni references

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: reference table overflow

## Implementation
- [ ] delete local refs in loops
- [ ] pair NewGlobalRef with delete
- [ ] never cache local refs

## Safety & Verification
- [ ] Guardrail respected: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- [ ] Verify: loop thousands of times
- [ ] Tools/checks recorded: cmake-build,gradle-build
