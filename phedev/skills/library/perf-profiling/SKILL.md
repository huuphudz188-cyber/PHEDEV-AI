---
name: perf-profiling
description: Perf profiling (Performance Optimization) — set a target metric.
category: Performance Optimization
keywords: profiler, slow code, cpu usage
aliases: perf profiling, performance, perf, toi uu, hieu nang, cham, profiling, latency, ram
tools: pytest
risk: medium
---

# Perf profiling

## When to use
Use this skill for **Performance Optimization** tasks involving: profiler, slow code, cpu usage.

## Triage first
Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.

## Workflow
1. Set a target metric.
2. Profile realistic load.
3. Optimise the top cost.

## Watch out
Micro-benchmarks unrepresentative.

## Guardrails
Optimize only measured bottlenecks and bound every cache with eviction and size limits.

## Verify
Before and after numbers.

## Recommended tools
pytest
