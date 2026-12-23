# Task Prompt — Perf render

Apply the **Perf render** (Performance Optimization) skill to: {task}

## Required discipline
- Triage: Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.
- Primary pitfall to check first: tying logic to frame rate.
- Guardrail: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- Tools to prefer: pytest

## Steps
1. Measure frame time not average FPS.
2. Move work off the render thread.
3. Avoid per-frame allocation.

## Done criteria
Frame-time percentiles.
