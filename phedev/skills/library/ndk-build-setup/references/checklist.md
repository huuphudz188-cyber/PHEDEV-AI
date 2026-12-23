# Checklist — Ndk build setup

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: missing ABI on device

## Implementation
- [ ] pin the NDK version
- [ ] set abiFilters
- [ ] check the .so is packaged

## Safety & Verification
- [ ] Guardrail respected: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- [ ] Verify: list lib folders inside the APK
- [ ] Tools/checks recorded: cmake-build,gradle-build
