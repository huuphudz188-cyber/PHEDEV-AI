# Task Prompt — Ndk cmake android

Apply the **Ndk cmake android** (Android NDK) skill to: {task}

## Required discipline
- Triage: Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.
- Primary pitfall to check first: host libraries leaking into cross build.
- Guardrail: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Use the NDK toolchain file.
2. Declare minSdk as ANDROID_PLATFORM.
3. Link log and android as needed.

## Done criteria
Build every ABI.
