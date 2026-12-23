# Checklist — Android logcat

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: reading only the top frame

## Implementation
- [ ] filter by process
- [ ] locate Caused by
- [ ] deobfuscate with the mapping file

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: reproduce on the same build
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
