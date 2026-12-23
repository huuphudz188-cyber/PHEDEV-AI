# Task Prompt — Jni signatures

Apply the **Jni signatures** (JNI) skill to: {task}

## Required discipline
- Triage: Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.
- Primary pitfall to check first: obfuscation renaming native methods.
- Guardrail: Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Compare Java declaration with native symbol.
2. Use extern C.
3. Verify with javap -s.

## Done criteria
Library loads and method resolves.
