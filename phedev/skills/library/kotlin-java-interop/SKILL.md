---
name: kotlin-java-interop
description: Kotlin java interop (Kotlin Development) — annotate nullability on Java side.
category: Kotlin Development
keywords: kotlin interop, jvmstatic
aliases: kotlin java interop, kotlin, kt, coroutines, flow, loi kotlin
tools: gradle-test,gradle-build
risk: medium
---

# Kotlin java interop

## When to use
Use this skill for **Kotlin Development** tasks involving: kotlin interop, jvmstatic.

## Triage first
Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.

## Workflow
1. Annotate nullability on Java side.
2. Use JvmName and JvmOverloads deliberately.
3. Check SAM conversions.

## Watch out
Silent platform-type NPE.

## Guardrails
Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.

## Verify
Call from both languages.

## Recommended tools
gradle-test,gradle-build
