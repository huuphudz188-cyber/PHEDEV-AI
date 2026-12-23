# Task Prompt — Perf latency

Apply the **Perf latency** (Performance Optimization) skill to: {task}

## Required discipline
- Triage: Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.
- Primary pitfall to check first: averages hiding tails.
- Guardrail: Optimize only measured bottlenecks and bound every cache with eviction and size limits.
- Tools to prefer: pytest

## Steps
1. Break down the request.
2. Parallelise independent IO.
3. Set timeouts.

## Done criteria
Compare percentiles.
