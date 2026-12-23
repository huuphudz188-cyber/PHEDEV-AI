# Checklist — Ndk native crash

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: symbols from a different build

## Implementation
- [ ] collect the tombstone
- [ ] symbolise with ndk-stack
- [ ] keep unstripped libraries

## Safety & Verification
- [ ] Guardrail respected: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- [ ] Verify: frames resolve to source lines
- [ ] Tools/checks recorded: cmake-build,gradle-build
