# Checklist — Ndk performance

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: optimising unprofiled code

## Implementation
- [ ] profile a release build
- [ ] find hot symbols
- [ ] batch JNI crossings

## Safety & Verification
- [ ] Guardrail respected: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- [ ] Verify: compare simpleperf reports
- [ ] Tools/checks recorded: cmake-build,gradle-build
