# Checklist — Android gradle build

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: cleaning repeatedly without reading logs

## Implementation
- [ ] find the first error
- [ ] match AGP, Gradle and JDK
- [ ] check manifest merger output

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: assembleDebug succeeds
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
