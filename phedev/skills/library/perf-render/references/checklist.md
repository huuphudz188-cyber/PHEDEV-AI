# Checklist — Perf render

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: tying logic to frame rate

## Implementation
- [ ] measure frame time not average FPS
- [ ] move work off the render thread
- [ ] avoid per-frame allocation

## Safety & Verification
- [ ] Guardrail respected: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- [ ] Verify: frame-time percentiles
- [ ] Tools/checks recorded: pytest
