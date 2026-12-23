# Task Prompt — Java concurrency

Apply the **Java concurrency** (Java Development) skill to: {task}

## Required discipline
- Triage: Read the first Caused by line, verify nullability and resource closing paths across callers.
- Primary pitfall to check first: check-then-act on concurrent maps.
- Guardrail: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- Tools to prefer: gradle-test,gradle-build,mvn-test,mvn-compile

## Steps
1. Prefer immutable messages.
2. Size pools deliberately.
3. Shut executors down.

## Done criteria
Stress test with many iterations.
