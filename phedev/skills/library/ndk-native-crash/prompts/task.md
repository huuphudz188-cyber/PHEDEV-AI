# Task Prompt — Ndk native crash

Apply the **Ndk native crash** (Android NDK) skill to: {task}

## Required discipline
- Triage: Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.
- Primary pitfall to check first: symbols from a different build.
- Guardrail: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Collect the tombstone.
2. Symbolise with ndk-stack.
3. Keep unstripped libraries.

## Done criteria
Frames resolve to source lines.
