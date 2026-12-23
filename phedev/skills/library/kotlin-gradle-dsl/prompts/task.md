# Task Prompt — Kotlin gradle dsl

Apply the **Kotlin gradle dsl** (Kotlin Development) skill to: {task}

## Required discipline
- Triage: Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.
- Primary pitfall to check first: mixed Groovy and KTS syntax.
- Guardrail: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- Tools to prefer: gradle-test,gradle-build

## Steps
1. Centralise versions in a catalog.
2. Align Kotlin and compiler plugin versions.
3. Read the first failure.

## Done criteria
Gradle help succeeds.
