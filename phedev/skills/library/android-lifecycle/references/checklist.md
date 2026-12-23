# Checklist — Android lifecycle

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: leaking an Activity in a singleton

## Implementation
- [ ] hold state in ViewModel
- [ ] save small state in SavedStateHandle
- [ ] release in matching callbacks

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: rotate and kill the process
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
