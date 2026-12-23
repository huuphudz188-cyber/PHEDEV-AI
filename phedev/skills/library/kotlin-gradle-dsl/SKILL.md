---
name: kotlin-gradle-dsl
description: Kotlin gradle dsl (Kotlin Development) — centralise versions in a catalog.
category: Kotlin Development
keywords: build.gradle.kts, kotlin dsl
aliases: kotlin gradle dsl, kotlin, kt, coroutines, flow, loi kotlin
tools: gradle-test,gradle-build
risk: medium
---

# Kotlin gradle dsl

## When to use
Use this skill for **Kotlin Development** tasks involving: build.gradle.kts, kotlin dsl.

## Triage first
Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.

## Workflow
1. Centralise versions in a catalog.
2. Align Kotlin and compiler plugin versions.
3. Read the first failure.

## Watch out
Mixed Groovy and KTS syntax.

## Guardrails
Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.

## Verify
Gradle help succeeds.

## Recommended tools
gradle-test,gradle-build
