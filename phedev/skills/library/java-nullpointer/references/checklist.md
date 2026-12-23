# Checklist — Java nullpointer

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: catching NPE to continue

## Implementation
- [ ] read the helpful NPE message
- [ ] fix the producer of null
- [ ] use Objects.requireNonNull at boundaries

## Safety & Verification
- [ ] Guardrail respected: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- [ ] Verify: regression test with the null case
- [ ] Tools/checks recorded: gradle-test,gradle-build,mvn-test,mvn-compile
