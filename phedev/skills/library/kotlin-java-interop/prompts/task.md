# Task Prompt — Kotlin java interop

Apply the **Kotlin java interop** (Kotlin Development) skill to: {task}

## Required discipline
- Triage: Inspect Gradle Kotlin DSL, coroutine scopes/dispatchers, and Java interop nullability boundaries.
- Primary pitfall to check first: silent platform-type NPE.
- Guardrail: Always rethrow CancellationException and avoid GlobalScope or unsafe !! assertions.
- Tools to prefer: gradle-test,gradle-build

## Steps
1. Annotate nullability on Java side.
2. Use JvmName and JvmOverloads deliberately.
3. Check SAM conversions.

## Done criteria
Call from both languages.
