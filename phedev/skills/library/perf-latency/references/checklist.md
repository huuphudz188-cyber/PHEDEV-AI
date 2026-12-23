# Checklist — Perf latency

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: averages hiding tails

## Implementation
- [ ] break down the request
- [ ] parallelise independent IO
- [ ] set timeouts

## Safety & Verification
- [ ] Guardrail respected: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- [ ] Verify: compare percentiles
- [ ] Tools/checks recorded: pytest
