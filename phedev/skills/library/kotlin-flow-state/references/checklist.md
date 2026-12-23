# Checklist — Kotlin flow state

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: collecting in a dead lifecycle

## Implementation
- [ ] expose read-only flows
- [ ] collect with lifecycle awareness
- [ ] model state as immutable data

## Safety & Verification
- [ ] Guardrail respected: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- [ ] Verify: test emissions in order
- [ ] Tools/checks recorded: gradle-test,gradle-build
