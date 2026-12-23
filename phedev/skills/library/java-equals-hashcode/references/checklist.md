# Checklist — Java equals hashcode

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: using == on objects

## Implementation
- [ ] override both together
- [ ] use equals for strings
- [ ] keep hash keys immutable

## Safety & Verification
- [ ] Guardrail respected: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- [ ] Verify: collection lookup test
- [ ] Tools/checks recorded: gradle-test,gradle-build,mvn-test,mvn-compile
