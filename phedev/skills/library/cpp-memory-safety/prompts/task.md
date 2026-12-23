# Task Prompt — Cpp memory safety

Apply the **Cpp memory safety** (C and C++) skill to: {task}

## Required discipline
- Triage: Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.
- Primary pitfall to check first: dangling string_view or iterator.
- Guardrail: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- Tools to prefer: cmake-build,ctest

## Steps
1. Build with AddressSanitizer.
2. Express ownership with smart pointers.
3. Check every size computation.

## Done criteria
Sanitizer run is clean.
