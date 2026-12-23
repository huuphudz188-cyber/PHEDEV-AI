---
name: ndk-hwasan
description: Ndk hwasan (Android NDK) — enable sanitizer in debug.
category: Android NDK
keywords: address sanitizer android, hwasan
aliases: ndk hwasan, ndk, so, abi, native android, crash native, c++ android
tools: cmake-build,gradle-build
risk: high
---

# Ndk hwasan

## When to use
Use this skill for **Android NDK** tasks involving: address sanitizer android, hwasan.

## Triage first
Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.

## Workflow
1. Enable sanitizer in debug.
2. Reproduce the flow.
3. Fix the first report.

## Watch out
Later reports are cascades.

## Guardrails
Verify 16 KB ELF page alignment and never ship mismatched debug symbols.

## Verify
Clean sanitizer run.

## Recommended tools
cmake-build,gradle-build
