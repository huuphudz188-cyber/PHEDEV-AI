# Task Prompt — Kotlin coroutines

Apply the **Kotlin coroutines** (Kotlin Development) skill to: {task}

## Required discipline
- Triage: Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.
- Primary pitfall to check first: GlobalScope leaks.
- Guardrail: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- Tools to prefer: gradle-test,gradle-build

## Steps
1. Use structured scopes.
2. Switch dispatcher for blocking IO.
3. Rethrow CancellationException.

## Done criteria
RunTest with virtual time.
