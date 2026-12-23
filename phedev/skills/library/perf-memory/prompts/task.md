# Task Prompt — Perf memory

Apply the **Perf memory** (Performance Optimization) skill to: {task}

## Required discipline
- Triage: Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.
- Primary pitfall to check first: caches without eviction.
- Guardrail: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- Tools to prefer: pytest

## Steps
1. Measure peak and steady state.
2. Find large retainers.
3. Stream or bound.

## Done criteria
Peak under budget.
