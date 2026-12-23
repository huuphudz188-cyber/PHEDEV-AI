---
name: perf-latency
description: Perf latency (Performance Optimization) — break down the request.
category: Performance Optimization
keywords: latency, p99
aliases: perf latency, performance, perf, toi uu, hieu nang, cham, profiling, ram
tools: pytest
risk: medium
---

# Perf latency

## When to use
Use this skill for **Performance Optimization** tasks involving: latency, p99.

## Triage first
Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.

## Workflow
1. Break down the request.
2. Parallelise independent IO.
3. Set timeouts.

## Watch out
Averages hiding tails.

## Guardrails
Optimize only measured bottlenecks and bound every cache with eviction and size limits.

## Verify
Compare percentiles.

## Recommended tools
pytest
