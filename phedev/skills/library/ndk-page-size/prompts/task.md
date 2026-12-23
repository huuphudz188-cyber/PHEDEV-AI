# Task Prompt — Ndk page size

Apply the **Ndk page size** (Android NDK) skill to: {task}

## Required discipline
- Triage: Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.
- Primary pitfall to check first: prebuilt libraries left unaligned.
- Guardrail: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Check ELF segment alignment.
2. Rebuild third-party libs.
3. Avoid hardcoded 4096.

## Done criteria
Readelf -l shows the expected alignment.
