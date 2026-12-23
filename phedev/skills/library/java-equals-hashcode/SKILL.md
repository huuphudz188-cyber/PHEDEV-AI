---
name: java-equals-hashcode
description: Java equals hashcode (Java Development) — override both together.
category: Java Development
keywords: equals, hashcode, string comparison java
aliases: java equals hashcode, java, jvm, gradle, maven, loi java
tools: gradle-test,gradle-build,mvn-test,mvn-compile
risk: medium
---

# Java equals hashcode

## When to use
Use this skill for **Java Development** tasks involving: equals, hashcode, string comparison java.

## Triage first
Read the first Caused by line, verify nullability and resource closing paths across callers.

## Workflow
1. Override both together.
2. Use equals for strings.
3. Keep hash keys immutable.

## Watch out
Using == on objects.

## Guardrails
Never catch NullPointerException as control flow; always close streams via try-with-resources.

## Verify
Collection lookup test.

## Recommended tools
gradle-test,gradle-build,mvn-test,mvn-compile
