---
name: perf-memory
description: Perf memory (Performance Optimization) — measure peak and steady state.
category: Performance Optimization
keywords: memory usage, allocation
aliases: perf memory, performance, perf, toi uu, hieu nang, cham, profiling, latency, ram
tools: pytest
risk: medium
---

# Perf memory

## When to use
Use this skill for **Performance Optimization** tasks involving: memory usage, allocation.

## Triage first
Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.

## Workflow
1. Measure peak and steady state.
2. Find large retainers.
3. Stream or bound.

## Watch out
Caches without eviction.

## Guardrails
Optimize only measured bottlenecks and bound every cache with eviction and size limits.

## Verify
Peak under budget.

## Recommended tools
pytest
