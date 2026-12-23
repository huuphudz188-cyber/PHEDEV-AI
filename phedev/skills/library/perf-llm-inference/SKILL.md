---
name: perf-llm-inference
description: Perf llm inference (Performance Optimization) — measure load and generation separately.
category: Performance Optimization
keywords: tokens per second, llama.cpp performance, context size
aliases: perf llm inference, performance, perf, toi uu, hieu nang, cham, profiling, latency, ram
tools: pytest
risk: medium
---

# Perf llm inference

## When to use
Use this skill for **Performance Optimization** tasks involving: tokens per second, llama.cpp performance, context size.

## Triage first
Define the target metric (p99/tok-s/RAM/frame-time) and measure a reproducible baseline before editing.

## Workflow
1. Measure load and generation separately.
2. Tune threads, batch and layers.
3. Reduce context if swapping.

## Watch out
Oversubscribing threads.

## Guardrails
Optimize only measured bottlenecks and bound every cache with eviction and size limits.

## Verify
Same prompt and seed comparison.

## Recommended tools
pytest
