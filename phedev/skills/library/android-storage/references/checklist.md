# Checklist — Android storage

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: hardcoded /sdcard paths

## Implementation
- [ ] use app-specific dirs by default
- [ ] use SAF for user files
- [ ] persist URI grants

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: test on minSdk and target
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
