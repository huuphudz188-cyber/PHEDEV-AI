# Task Prompt — Perf profiling

Apply the **Perf profiling** (Performance Optimization) skill to: {task}

## Required discipline
- Triage: Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.
- Primary pitfall to check first: micro-benchmarks unrepresentative.
- Guardrail: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- Tools to prefer: pytest

## Steps
1. Set a target metric.
2. Profile realistic load.
3. Optimise the top cost.

## Done criteria
Before and after numbers.
