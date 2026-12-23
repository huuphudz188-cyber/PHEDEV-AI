# Checklist — Java resources

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: platform default charset

## Implementation
- [ ] wrap closeables in try-with-resources
- [ ] set charset explicitly
- [ ] bound reads

## Safety & Verification
- [ ] Guardrail respected: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- [ ] Verify: test with a failing stream
- [ ] Tools/checks recorded: gradle-test,gradle-build,mvn-test,mvn-compile
