# Task Prompt — Java nullpointer

Apply the **Java nullpointer** (Java Development) skill to: {task}

## Required discipline
- Triage: Read the first Caused by line, verify nullability and resource closing paths across callers.
- Primary pitfall to check first: catching NPE to continue.
- Guardrail: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- Tools to prefer: gradle-test,gradle-build,mvn-test,mvn-compile

## Steps
1. Read the helpful NPE message.
2. Fix the producer of null.
3. Use Objects.requireNonNull at boundaries.

## Done criteria
Regression test with the null case.
