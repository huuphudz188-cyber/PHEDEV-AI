# Task Prompt — Jni references

Apply the **Jni references** (JNI) skill to: {task}

## Required discipline
- Triage: Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.
- Primary pitfall to check first: reference table overflow.
- Guardrail: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Delete local refs in loops.
2. Pair NewGlobalRef with delete.
3. Never cache local refs.

## Done criteria
Loop thousands of times.
