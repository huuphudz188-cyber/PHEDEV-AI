# Checklist — Ndk hwasan

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: later reports are cascades

## Implementation
- [ ] enable sanitizer in debug
- [ ] reproduce the flow
- [ ] fix the first report

## Safety & Verification
- [ ] Guardrail respected: Verify 16 KB ELF page alignment and never ship mismatched debug symbols.
- [ ] Verify: clean sanitizer run
- [ ] Tools/checks recorded: cmake-build,gradle-build
