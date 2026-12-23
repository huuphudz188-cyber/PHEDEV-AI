# Checklist — Kotlin gradle dsl

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: mixed Groovy and KTS syntax

## Implementation
- [ ] centralise versions in a catalog
- [ ] align Kotlin and compiler plugin versions
- [ ] read the first failure

## Safety & Verification
- [ ] Guardrail respected: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- [ ] Verify: gradle help succeeds
- [ ] Tools/checks recorded: gradle-test,gradle-build
