---
name: cpp-undefined-behavior
description: Cpp undefined behavior (C and C++) — compile with warnings and UBSan.
category: C and C++
keywords: undefined behavior, ubsan
aliases: cpp undefined behavior, c, cpp, c++, native, segfault, con tro, bo nho c++
tools: cmake-build,ctest
risk: high
---

# Cpp undefined behavior

## When to use
Use this skill for **C and C++** tasks involving: undefined behavior, ubsan.

## Triage first
Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.

## Workflow
1. Compile with warnings and UBSan.
2. Check signed overflow and aliasing.
3. Initialise all members.

## Watch out
Works in debug, breaks in release.

## Guardrails
Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.

## Verify
UBSan reports nothing.

## Recommended tools
cmake-build,ctest
