# Checklist — Android compose

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: allocating state without remember

## Implementation
- [ ] hoist state
- [ ] keep composables side-effect free
- [ ] use stable keys in lists

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: inspect recomposition counts
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
