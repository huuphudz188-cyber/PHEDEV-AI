# Task Prompt — Kotlin flow state

Apply the **Kotlin flow state** (Kotlin Development) skill to: {task}

## Required discipline
- Triage: Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.
- Primary pitfall to check first: collecting in a dead lifecycle.
- Guardrail: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- Tools to prefer: gradle-test,gradle-build

## Steps
1. Expose read-only flows.
2. Collect with lifecycle awareness.
3. Model state as immutable data.

## Done criteria
Test emissions in order.
