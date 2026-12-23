# Checklist — Java build gradle

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: dynamic versions breaking builds

## Implementation
- [ ] run with --stacktrace
- [ ] inspect dependencyInsight
- [ ] align JDK and plugin versions

## Safety & Verification
- [ ] Guardrail respected: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- [ ] Verify: clean build from scratch
- [ ] Tools/checks recorded: gradle-test,gradle-build,mvn-test,mvn-compile
