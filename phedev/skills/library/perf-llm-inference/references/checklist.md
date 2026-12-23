# Checklist — Perf llm inference

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: oversubscribing threads

## Implementation
- [ ] measure load and generation separately
- [ ] tune threads, batch and layers
- [ ] reduce context if swapping

## Safety & Verification
- [ ] Guardrail respected: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- [ ] Verify: same prompt and seed comparison
- [ ] Tools/checks recorded: pytest
