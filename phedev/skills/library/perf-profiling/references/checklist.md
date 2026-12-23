# Checklist — Perf profiling

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: micro-benchmarks unrepresentative

## Implementation
- [ ] set a target metric
- [ ] profile realistic load
- [ ] optimise the top cost

## Safety & Verification
- [ ] Guardrail respected: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- [ ] Verify: before and after numbers
- [ ] Tools/checks recorded: pytest
