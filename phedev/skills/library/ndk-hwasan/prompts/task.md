# Task Prompt — Ndk hwasan

Apply the **Ndk hwasan** (Android NDK) skill to: {task}

## Required discipline
- Triage: Check abiFilters, CMakeLists.txt toolchain args, packaged lib/<abi>/*.so files, and unstripped symbols.
- Primary pitfall to check first: later reports are cascades.
- Guardrail: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- Tools to prefer: cmake-build,gradle-build

## Steps
1. Enable sanitizer in debug.
2. Reproduce the flow.
3. Fix the first report.

## Done criteria
Clean sanitizer run.
