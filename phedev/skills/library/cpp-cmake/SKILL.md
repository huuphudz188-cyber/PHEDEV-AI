---
name: cpp-cmake
description: Cpp cmake (C and C++) — use target-based commands.
category: C and C++
keywords: cmake, cmakelists, linker error
aliases: cpp cmake, c, cpp, c++, native, segfault, con tro, bo nho c++
tools: cmake-build,ctest
risk: high
---

# Cpp cmake

## When to use
Use this skill for **C and C++** tasks involving: cmake, cmakelists, linker error.

## Triage first
Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.

## Workflow
1. Use target-based commands.
2. Read the first undefined symbol.
3. Separate debug and release builds.

## Watch out
Wrong link order or missing definition.

## Guardrails
Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.

## Verify
Configure from an empty build directory.

## Recommended tools
cmake-build,ctest
