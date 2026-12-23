# Checklist — Kotlin coroutines

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: GlobalScope leaks

## Implementation
- [ ] use structured scopes
- [ ] switch dispatcher for blocking IO
- [ ] rethrow CancellationException

## Safety & Verification
- [ ] Guardrail respected: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- [ ] Verify: runTest with virtual time
- [ ] Tools/checks recorded: gradle-test,gradle-build
