# Checklist — Android anr

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: runBlocking on main

## Implementation
- [ ] pull the ANR trace
- [ ] move disk and network off main
- [ ] check lock waits from UI thread

## Safety & Verification
- [ ] Guardrail respected: Respect runtime permissions and scoped storage; never block the UI thread.
- [ ] Verify: StrictMode shows no violations
- [ ] Tools/checks recorded: gradle-test,gradle-build,gradle-lint
