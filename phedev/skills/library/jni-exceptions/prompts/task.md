# Task Prompt — Jni exceptions

Apply the **Jni exceptions** (JNI) skill to: {task}

## Required discipline
- Triage: Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.
- Primary pitfall to check first: calling JNI with a pending exception.
- Guardrail: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Check after each call that can throw.
2. Return immediately.
3. Translate native errors to Java.

## Done criteria
Run with CheckJNI.
