---
name: cpp-memory-safety
description: Cpp memory safety (C and C++) — build with AddressSanitizer.
category: C and C++
keywords: segfault, use after free, asan, memory leak
aliases: cpp memory safety, c, cpp, c++, native, con tro, bo nho c++
tools: cmake-build,ctest
risk: high
---

# Cpp memory safety

## When to use
Use this skill for **C and C++** tasks involving: segfault, use after free, asan, memory leak.

## Triage first
Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.

## Workflow
1. Build with AddressSanitizer.
2. Express ownership with smart pointers.
3. Check every size computation.

## Watch out
Dangling string_view or iterator.

## Guardrails
Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.

## Verify
Sanitizer run is clean.

## Recommended tools
cmake-build,ctest
