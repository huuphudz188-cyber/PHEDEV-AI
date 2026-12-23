---
name: ndk-cmake-android
description: Ndk cmake android (Android NDK) — use the NDK toolchain file.
category: Android NDK
keywords: android cmake, prefab
aliases: ndk cmake android, ndk, so, abi, native android, crash native, c++ android
tools: cmake-build,gradle-build
risk: high
---

# Ndk cmake android

## When to use
Use this skill for **Android NDK** tasks involving: android cmake, prefab.

## Triage first
Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.

## Workflow
1. Use the NDK toolchain file.
2. Declare minSdk as ANDROID_PLATFORM.
3. Link log and android as needed.

## Watch out
Host libraries leaking into cross build.

## Guardrails
Verify 16 KB ELF page alignment and never ship mismatched debug symbols.

## Verify
Build every ABI.

## Recommended tools
cmake-build,gradle-build
