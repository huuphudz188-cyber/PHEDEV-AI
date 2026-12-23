---
name: kotlin-coroutines
description: Kotlin coroutines (Kotlin Development) — use structured scopes.
category: Kotlin Development
keywords: coroutine scope, kotlin flow, suspend
aliases: kotlin coroutines, kotlin, kt, coroutines, flow, loi kotlin
tools: gradle-test,gradle-build
risk: medium
---

# Kotlin coroutines

## When to use
Use this skill for **Kotlin Development** tasks involving: coroutine scope, kotlin flow, suspend.

## Triage first
Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.

## Workflow
1. Use structured scopes.
2. Switch dispatcher for blocking IO.
3. Rethrow CancellationException.

## Watch out
GlobalScope leaks.

## Guardrails
Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.

## Verify
RunTest with virtual time.

## Recommended tools
gradle-test,gradle-build
