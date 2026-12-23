# Task Prompt — Ndk performance

Apply the **Ndk performance** (Android NDK) skill to: {task}

## Required discipline
- Triage: Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.
- Primary pitfall to check first: optimising unprofiled code.
- Guardrail: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Profile a release build.
2. Find hot symbols.
3. Batch JNI crossings.

## Done criteria
Compare simpleperf reports.
