---
name: ndk-native-crash
description: Ndk native crash (Android NDK) — collect the tombstone.
category: Android NDK
keywords: tombstone, sigsegv, native crash
aliases: ndk native crash, ndk, so, abi, native android, crash native, c++ android
tools: cmake-build,gradle-build
risk: high
---

# Ndk native crash

## When to use
Use this skill for **Android NDK** tasks involving: tombstone, sigsegv, native crash.

## Triage first
Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.

## Workflow
1. Collect the tombstone.
2. Symbolise with ndk-stack.
3. Keep unstripped libraries.

## Watch out
Symbols from a different build.

## Guardrails
Verify 16 KB ELF page alignment and never ship mismatched debug symbols.

## Verify
Frames resolve to source lines.

## Recommended tools
cmake-build,gradle-build
