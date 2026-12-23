---
name: perf-caching
description: Perf caching (Performance Optimization) — define key and invalidation.
category: Performance Optimization
keywords: cache, caching strategy
aliases: perf caching, performance, perf, toi uu, hieu nang, cham, profiling, latency, ram
tools: pytest
risk: medium
---

# Perf caching

## When to use
Use this skill for **Performance Optimization** tasks involving: cache, caching strategy.

## Triage first
Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.

## Workflow
1. Define key and invalidation.
2. Bound size.
3. Measure hit rate.

## Watch out
Caching unvalidated or per-user data globally.

## Guardrails
Optimize only measured bottlenecks and bound every cache with eviction and size limits.

## Verify
Stale-data test.

## Recommended tools
pytest
