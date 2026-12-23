# Checklist — Ndk page size

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: prebuilt libraries left unaligned

## Implementation
- [ ] check ELF segment alignment
- [ ] rebuild third-party libs
- [ ] avoid hardcoded 4096

## Safety & Verification
- [ ] Guardrail respected: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- [ ] Verify: readelf -l shows the expected alignment
- [ ] Tools/checks recorded: cmake-build,gradle-build
