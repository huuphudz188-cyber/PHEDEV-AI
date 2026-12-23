# Task Prompt — Cpp cmake

Apply the **Cpp cmake** (C and C++) skill to: {task}

## Required discipline
- Triage: Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.
- Primary pitfall to check first: wrong link order or missing definition.
- Guardrail: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- Tools to prefer: cmake-build,ctest

## Steps
1. Use target-based commands.
2. Read the first undefined symbol.
3. Separate debug and release builds.

## Done criteria
Configure from an empty build directory.
