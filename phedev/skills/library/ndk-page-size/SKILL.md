---
name: ndk-page-size
description: Ndk page size (Android NDK) — check ELF segment alignment.
category: Android NDK
keywords: 16 kb, page size, elf alignment
aliases: ndk page size, ndk, so, abi, native android, crash native, c++ android
tools: cmake-build,gradle-build
risk: high
---

# Ndk page size

## When to use
Use this skill for **Android NDK** tasks involving: 16 kb, page size, elf alignment.

## Triage first
Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.

## Workflow
1. Check ELF segment alignment.
2. Rebuild third-party libs.
3. Avoid hardcoded 4096.

## Watch out
Prebuilt libraries left unaligned.

## Guardrails
Verify 16 KB ELF page alignment and never ship mismatched debug symbols.

## Verify
Readelf -l shows the expected alignment.

## Recommended tools
cmake-build,gradle-build
