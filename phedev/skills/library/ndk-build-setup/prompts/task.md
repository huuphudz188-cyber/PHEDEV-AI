# Task Prompt — Ndk build setup

Apply the **Ndk build setup** (Android NDK) skill to: {task}

## Required discipline
- Triage: Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.
- Primary pitfall to check first: missing ABI on device.
- Guardrail: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Pin the NDK version.
2. Set abiFilters.
3. Check the .so is packaged.

## Done criteria
List lib folders inside the APK.
