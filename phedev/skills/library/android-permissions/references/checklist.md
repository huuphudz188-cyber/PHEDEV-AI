# Checklist — Android permissions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: assuming a grant persists

## Implementation
- [ ] request at point of use
- [ ] handle permanent denial
- [ ] check behaviour per targetSdk

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: test deny and revoke
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
