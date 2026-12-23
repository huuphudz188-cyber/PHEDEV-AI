---
name: kotlin-null-safety
description: Kotlin null safety (Kotlin Development) — replace !! with explicit handling.
category: Kotlin Development
keywords: kotlin null, lateinit
aliases: kotlin null safety, kotlin, kt, coroutines, flow, loi kotlin
tools: gradle-test,gradle-build
risk: medium
---

# Kotlin null safety

## When to use
Use this skill for **Kotlin Development** tasks involving: kotlin null, lateinit.

## Triage first
Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.

## Workflow
1. Replace !! with explicit handling.
2. Check platform types from Java.
3. Avoid lateinit for optional values.

## Watch out
UninitializedPropertyAccessException.

## Guardrails
Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.

## Verify
Test the null path.

## Recommended tools
gradle-test,gradle-build
