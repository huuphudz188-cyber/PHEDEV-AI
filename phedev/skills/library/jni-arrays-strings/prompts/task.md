# Task Prompt — Jni arrays strings

Apply the **Jni arrays strings** (JNI) skill to: {task}

## Required discipline
- Triage: Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.
- Primary pitfall to check first: modified UTF-8 differs from UTF-8.
- Guardrail: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Check null and length.
2. Release every acquired pointer.
3. Use region copies for small data.

## Done criteria
Test non-BMP characters.
