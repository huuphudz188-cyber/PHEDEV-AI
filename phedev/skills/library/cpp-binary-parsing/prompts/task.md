# Task Prompt — Cpp binary parsing

Apply the **Cpp binary parsing** (C and C++) skill to: {task}

## Required discipline
- Triage: Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.
- Primary pitfall to check first: casting a buffer to a struct.
- Guardrail: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- Tools to prefer: cmake-build,ctest

## Steps
1. Check length before each read.
2. Decode bytes explicitly by endianness.
3. Reject trailing garbage if the format forbids it.

## Done criteria
Fuzz with truncated inputs.
