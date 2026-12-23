# Checklist — Perf caching

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: caching unvalidated or per-user data globally

## Implementation
- [ ] define key and invalidation
- [ ] bound size
- [ ] measure hit rate

## Safety & Verification
- [ ] Guardrail respected: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- [ ] Verify: stale-data test
- [ ] Tools/checks recorded: pytest
