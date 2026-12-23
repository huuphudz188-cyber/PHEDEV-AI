---
name: cpp-concurrency
description: Cpp concurrency (C and C++) — list shared state.
category: C and C++
keywords: std thread, mutex, data race, c++ thread
aliases: cpp concurrency, c, cpp, c++, native, segfault, con tro, bo nho c++
tools: cmake-build,ctest
risk: high
---

# Cpp concurrency

## When to use
Use this skill for **C and C++** tasks involving: std thread, mutex, data race, c++ thread.

## Triage first
Inspect CMakeLists.txt, headers, ownership boundaries, and buffer lengths before patching.

## Workflow
1. List shared state.
2. Use lock_guard and a fixed lock order.
3. Join every thread.

## Watch out
Condition wait without predicate.

## Guardrails
Check integer overflow, NUL terminators, and lifetimes; validate under ASan/UBSan/TSan where available.

## Verify
Run under ThreadSanitizer.

## Recommended tools
cmake-build,ctest
