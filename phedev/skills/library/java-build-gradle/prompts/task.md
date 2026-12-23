# Task Prompt — Java build gradle

Apply the **Java build gradle** (Java Development) skill to: {task}

## Required discipline
- Triage: Read the first Caused by line, verify nullability and resource closing paths across callers.
- Primary pitfall to check first: dynamic versions breaking builds.
- Guardrail: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- Tools to prefer: gradle-test,gradle-build,mvn-test,mvn-compile

## Steps
1. Run with --stacktrace.
2. Inspect dependencyInsight.
3. Align JDK and plugin versions.

## Done criteria
Clean build from scratch.
