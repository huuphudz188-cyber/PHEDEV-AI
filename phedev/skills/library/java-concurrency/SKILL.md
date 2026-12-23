---
name: java-concurrency
description: Java concurrency (Java Development) — prefer immutable messages.
category: Java Development
keywords: java thread, synchronized, executorservice, concurrenthashmap
aliases: java concurrency, java, jvm, gradle, maven, loi java
tools: gradle-test,gradle-build,mvn-test,mvn-compile
risk: medium
---

# Java concurrency

## When to use
Use this skill for **Java Development** tasks involving: java thread, synchronized, executorservice, concurrenthashmap.

## Triage first
Read the first Caused by line, verify nullability and resource closing paths across callers.

## Workflow
1. Prefer immutable messages.
2. Size pools deliberately.
3. Shut executors down.

## Watch out
Check-then-act on concurrent maps.

## Guardrails
Never catch NullPointerException as control flow; always close streams via try-with-resources.

## Verify
Stress test with many iterations.

## Recommended tools
gradle-test,gradle-build,mvn-test,mvn-compile
