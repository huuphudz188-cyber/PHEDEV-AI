# Task Prompt — Perf llm inference

Apply the **Perf llm inference** (Performance Optimization) skill to: {task}

## Required discipline
- Triage: Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.
- Primary pitfall to check first: oversubscribing threads.
- Guardrail: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- Tools to prefer: pytest

## Steps
1. Measure load and generation separately.
2. Tune threads, batch and layers.
3. Reduce context if swapping.

## Done criteria
Same prompt and seed comparison.
