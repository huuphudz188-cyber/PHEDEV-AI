---
name: java-nullpointer
description: Java nullpointer (Java Development) — read the helpful NPE message.
category: Java Development
keywords: nullpointerexception, npe, java null
aliases: java nullpointer, java, jvm, gradle, maven, loi java
tools: gradle-test,gradle-build,mvn-test,mvn-compile
risk: medium
---

# Java nullpointer

## When to use
Use this skill for **Java Development** tasks involving: nullpointerexception, npe, java null.

## Triage first
Read the first Caused by line, verify nullability and resource closing paths across callers.

## Workflow
1. Read the helpful NPE message.
2. Fix the producer of null.
3. Use Objects.requireNonNull at boundaries.

## Watch out
Catching NPE to continue.

## Guardrails
Never catch NullPointerException as control flow; always close streams via try-with-resources.

## Verify
Regression test with the null case.

## Recommended tools
gradle-test,gradle-build,mvn-test,mvn-compile
