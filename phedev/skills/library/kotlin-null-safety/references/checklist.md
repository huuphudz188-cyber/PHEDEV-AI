# Checklist — Kotlin null safety

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: UninitializedPropertyAccessException

## Implementation
- [ ] replace !! with explicit handling
- [ ] check platform types from Java
- [ ] avoid lateinit for optional values

## Safety & Verification
- [ ] Guardrail respected: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- [ ] Verify: test the null path
- [ ] Tools/checks recorded: gradle-test,gradle-build
