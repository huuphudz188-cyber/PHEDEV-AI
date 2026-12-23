---
name: ndk-build-setup
description: Ndk build setup (Android NDK) — pin the NDK version.
category: Android NDK
keywords: ndk, externalnativebuild, abi
aliases: ndk build setup, so, native android, crash native, c++ android
tools: cmake-build,gradle-build
risk: high
---

# Ndk build setup

## When to use
Use this skill for **Android NDK** tasks involving: ndk, externalnativebuild, abi.

## Triage first
Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.

## Workflow
1. Pin the NDK version.
2. Set abiFilters.
3. Check the .so is packaged.

## Watch out
Missing ABI on device.

## Guardrails
Verify 16 KB ELF page alignment and never ship mismatched debug symbols.

## Verify
List lib folders inside the APK.

## Recommended tools
cmake-build,gradle-build
