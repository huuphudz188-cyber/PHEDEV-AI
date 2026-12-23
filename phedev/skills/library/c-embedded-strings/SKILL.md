---
name: c-embedded-strings
description: C embedded strings (C and C++) — track buffer capacity.
category: C and C++
keywords: strcpy, buffer overflow, c string
aliases: c embedded strings, c, cpp, c++, native, segfault, con tro, bo nho c++
tools: cmake-build,ctest
risk: high
---

# C embedded strings

## When to use
Use this skill for **C and C++** tasks involving: strcpy, buffer overflow, c string.

## Triage first
Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.

## Workflow
1. Track buffer capacity.
2. Use snprintf and check its return.
3. Validate terminators.

## Watch out
Off-by-one for the NUL byte.

## Guardrails
Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.

## Verify
Test maximum and maximum plus one.

## Recommended tools
cmake-build,ctest
