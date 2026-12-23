# Checklist — Perf memory

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: caches without eviction

## Implementation
- [ ] measure peak and steady state
- [ ] find large retainers
- [ ] stream or bound

## Safety & Verification
- [ ] Guardrail respected: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- [ ] Verify: peak under budget
- [ ] Tools/checks recorded: pytest
