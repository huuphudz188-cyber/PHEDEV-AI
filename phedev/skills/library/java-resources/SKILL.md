---
name: java-resources
description: Java resources (Java Development) — wrap closeables in try-with-resources.
category: Java Development
keywords: try with resources, java io leak
aliases: java resources, java, jvm, gradle, maven, loi java
tools: gradle-test,gradle-build,mvn-test,mvn-compile
risk: medium
---

# Java resources

## When to use
Use this skill for **Java Development** tasks involving: try with resources, java io leak.

## Triage first
Read the first Caused by line, verify nullability and resource closing paths across callers.

## Workflow
1. Wrap closeables in try-with-resources.
2. Set charset explicitly.
3. Bound reads.

## Watch out
Platform default charset.

## Guardrails
Never catch NullPointerException as control flow; always close streams via try-with-resources.

## Verify
Test with a failing stream.

## Recommended tools
gradle-test,gradle-build,mvn-test,mvn-compile
