# Task Prompt — Java collections performance

Apply the **Java collections performance** (Java Development) skill to: {task}

## Required discipline
- Triage: Read the first Caused by line, verify nullability and resource closing paths across callers.
- Primary pitfall to check first: linear contains inside loops.
- Guardrail: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- Tools to prefer: gradle-test,gradle-build,mvn-test,mvn-compile

## Steps
1. Choose by access pattern.
2. Presize large collections.
3. Avoid boxing in hot loops.

## Done criteria
Measure with a benchmark harness.
