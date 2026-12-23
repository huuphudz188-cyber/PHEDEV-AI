# Task Prompt — Java equals hashcode

Apply the **Java equals hashcode** (Java Development) skill to: {task}

## Required discipline
- Triage: Read the first Caused by line, verify nullability and resource closing paths across callers.
- Primary pitfall to check first: using == on objects.
- Guardrail: Never catch NullPointerException as control flow; always close streams via try-with-resources.
- Tools to prefer: gradle-test,gradle-build,mvn-test,mvn-compile

## Steps
1. Override both together.
2. Use equals for strings.
3. Keep hash keys immutable.

## Done criteria
Collection lookup test.
