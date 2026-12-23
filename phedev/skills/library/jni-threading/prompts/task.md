# Task Prompt — Jni threading

Apply the **Jni threading** (JNI) skill to: {task}

## Required discipline
- Triage: Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.
- Primary pitfall to check first: FindClass using system loader on native threads.
- Guardrail: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Cache JavaVM not JNIEnv.
2. Attach native threads.
3. Detach before exit.

## Done criteria
Callback from a new thread.
