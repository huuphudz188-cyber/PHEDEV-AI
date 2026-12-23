# Task Prompt — Cpp undefined behavior

Apply the **Cpp undefined behavior** (C and C++) skill to: {task}

## Required discipline
- Triage: Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.
- Primary pitfall to check first: works in debug, breaks in release.
- Guardrail: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- Tools to prefer: cmake-build,ctest

## Steps
1. Compile with warnings and UBSan.
2. Check signed overflow and aliasing.
3. Initialise all members.

## Done criteria
UBSan reports nothing.
