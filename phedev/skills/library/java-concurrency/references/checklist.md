# Checklist — Java concurrency

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: check-then-act on concurrent maps

## Implementation
- [ ] prefer immutable messages
- [ ] size pools deliberately
- [ ] shut executors down

## Safety & Verification
- [ ] Guardrail respected: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- [ ] Verify: stress test with many iterations
- [ ] Tools/checks recorded: gradle-test,gradle-build,mvn-test,mvn-compile
