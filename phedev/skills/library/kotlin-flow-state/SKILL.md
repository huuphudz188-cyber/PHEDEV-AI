---
name: kotlin-flow-state
description: Kotlin flow state (Kotlin Development) — expose read-only flows.
category: Kotlin Development
keywords: stateflow, sharedflow
aliases: kotlin flow state, kotlin, kt, coroutines, flow, loi kotlin
tools: gradle-test,gradle-build
risk: medium
---

# Kotlin flow state

## When to use
Use this skill for **Kotlin Development** tasks involving: stateflow, sharedflow.

## Triage first
Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.

## Workflow
1. Expose read-only flows.
2. Collect with lifecycle awareness.
3. Model state as immutable data.

## Watch out
Collecting in a dead lifecycle.

## Guardrails
Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.

## Verify
Test emissions in order.

## Recommended tools
gradle-test,gradle-build
