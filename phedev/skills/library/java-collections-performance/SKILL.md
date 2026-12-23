---
name: java-collections-performance
description: Java collections performance (Java Development) — choose by access pattern.
category: Java Development
keywords: java collections, arraylist, hashmap performance
aliases: java collections performance, java, jvm, gradle, maven, loi java
tools: gradle-test,gradle-build,mvn-test,mvn-compile
risk: medium
---

# Java collections performance

## When to use
Use this skill for **Java Development** tasks involving: java collections, arraylist, hashmap performance.

## Triage first
Read the first Caused by line, verify nullability and resource closing paths across callers.

## Workflow
1. Choose by access pattern.
2. Presize large collections.
3. Avoid boxing in hot loops.

## Watch out
Linear contains inside loops.

## Guardrails
Never catch NullPointerException as control flow; always close streams via try-with-resources.

## Verify
Measure with a benchmark harness.

## Recommended tools
gradle-test,gradle-build,mvn-test,mvn-compile
