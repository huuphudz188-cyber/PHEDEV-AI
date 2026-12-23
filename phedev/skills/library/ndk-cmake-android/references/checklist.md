# Checklist — Ndk cmake android

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: host libraries leaking into cross build

## Implementation
- [ ] use the NDK toolchain file
- [ ] declare minSdk as ANDROID_PLATFORM
- [ ] link log and android as needed

## Safety & Verification
- [ ] Guardrail respected: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- [ ] Verify: build every ABI
- [ ] Tools/checks recorded: cmake-build,gradle-build
