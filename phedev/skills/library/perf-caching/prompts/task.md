# Task Prompt — Perf caching

Apply the **Perf caching** (Performance Optimization) skill to: {task}

## Required discipline
- Triage: Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.
- Primary pitfall to check first: caching unvalidated or per-user data globally.
- Guardrail: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- Tools to prefer: pytest

## Steps
1. Define key and invalidation.
2. Bound size.
3. Measure hit rate.

## Done criteria
Stale-data test.
