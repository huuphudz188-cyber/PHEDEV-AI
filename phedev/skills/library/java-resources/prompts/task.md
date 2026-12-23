# Task Prompt — Java resources

Apply the **Java resources** (Java Development) skill to: {task}

## Required discipline
- Triage: Read the first Caused by line, verify nullability and resource closing paths across callers.
- Primary pitfall to check first: platform default charset.
- Guardrail: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- Tools to prefer: gradle-test,gradle-build,mvn-test,mvn-compile

## Steps
1. Wrap closeables in try-with-resources.
2. Set charset explicitly.
3. Bound reads.

## Done criteria
Test with a failing stream.
