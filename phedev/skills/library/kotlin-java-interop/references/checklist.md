# Checklist — Kotlin java interop

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: silent platform-type NPE

## Implementation
- [ ] annotate nullability on Java side
- [ ] use JvmName and JvmOverloads deliberately
- [ ] check SAM conversions

## Safety & Verification
- [ ] Guardrail respected: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- [ ] Verify: call from both languages
- [ ] Tools/checks recorded: gradle-test,gradle-build
