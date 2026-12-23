# Task Prompt — Cpp concurrency

Apply the **Cpp concurrency** (C and C++) skill to: {task}

## Required discipline
- Triage: Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.
- Primary pitfall to check first: condition wait without predicate.
- Guardrail: Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.
- Tools to prefer: cmake-build,ctest

## Steps
1. List shared state.
2. Use lock_guard and a fixed lock order.
3. Join every thread.

## Done criteria
Run under ThreadSanitizer.
