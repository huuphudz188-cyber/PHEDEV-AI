---
name: cpp-binary-parsing
description: Cpp binary parsing (C and C++) — check length before each read.
category: C and C++
keywords: binary parser, endianness, struct parsing
aliases: cpp binary parsing, c, cpp, c++, native, segfault, con tro, bo nho c++
tools: cmake-build,ctest
risk: high
---

# Cpp binary parsing

## When to use
Use this skill for **C and C++** tasks involving: binary parser, endianness, struct parsing.

## Triage first
Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.

## Workflow
1. Check length before each read.
2. Decode bytes explicitly by endianness.
3. Reject trailing garbage if the format forbids it.

## Watch out
Casting a buffer to a struct.

## Guardrails
Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.

## Verify
Fuzz with truncated inputs.

## Recommended tools
cmake-build,ctest
