# Checklist — Java collections performance

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: linear contains inside loops

## Implementation
- [ ] choose by access pattern
- [ ] presize large collections
- [ ] avoid boxing in hot loops

## Safety & Verification
- [ ] Guardrail respected: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- [ ] Verify: measure with a benchmark harness
- [ ] Tools/checks recorded: gradle-test,gradle-build,mvn-test,mvn-compile
