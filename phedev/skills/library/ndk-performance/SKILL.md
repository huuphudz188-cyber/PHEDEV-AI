---
name: ndk-performance
description: Ndk performance (Android NDK) — profile a release build.
category: Android NDK
keywords: simpleperf, native profiling
aliases: ndk performance, ndk, so, abi, native android, crash native, c++ android
tools: cmake-build,gradle-build
risk: high
---

# Ndk performance

## When to use
Use this skill for **Android NDK** tasks involving: simpleperf, native profiling.

## Triage first
Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.

## Workflow
1. Profile a release build.
2. Find hot symbols.
3. Batch JNI crossings.

## Watch out
Optimising unprofiled code.

## Guardrails
Verify 16 KB ELF page alignment and never ship mismatched debug symbols.

## Verify
Compare simpleperf reports.

## Recommended tools
cmake-build,gradle-build
