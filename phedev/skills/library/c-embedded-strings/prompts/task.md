# Task Prompt — C embedded strings

Apply the **C embedded strings** (C and C++) skill to: {task}

## Required discipline
- Triage: Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.
- Primary pitfall to check first: off-by-one for the NUL byte.
- Guardrail: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- Tools to prefer: cmake-build,ctest

## Steps
1. Track buffer capacity.
2. Use snprintf and check its return.
3. Validate terminators.

## Done criteria
Test maximum and maximum plus one.
