---
name: perf-render
description: Perf render (Performance Optimization) — measure frame time not average FPS.
category: Performance Optimization
keywords: fps, frame time, jank
aliases: perf render, performance, perf, toi uu, hieu nang, cham, profiling, latency, ram
tools: pytest
risk: medium
---

# Perf render

## When to use
Use this skill for **Performance Optimization** tasks involving: fps, frame time, jank.

## Triage first
Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.

## Workflow
1. Measure frame time not average FPS.
2. Move work off the render thread.
3. Avoid per-frame allocation.

## Watch out
Tying logic to frame rate.

## Guardrails
Optimize only measured bottlenecks and bound every cache with eviction and size limits.

## Verify
Frame-time percentiles.

## Recommended tools
pytest
