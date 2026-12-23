# Task Prompt — Kotlin null safety

Apply the **Kotlin null safety** (Kotlin Development) skill to: {task}

## Required discipline
- Triage: Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.
- Primary pitfall to check first: UninitializedPropertyAccessException.
- Guardrail: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- Tools to prefer: gradle-test,gradle-build

## Steps
1. Replace !! with explicit handling.
2. Check platform types from Java.
3. Avoid lateinit for optional values.

## Done criteria
Test the null path.
