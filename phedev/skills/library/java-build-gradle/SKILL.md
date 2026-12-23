---
name: java-build-gradle
description: Java build gradle (Java Development) — run with --stacktrace.
category: Java Development
keywords: gradle, java build, dependency java
aliases: java build gradle, java, jvm, maven, loi java
tools: gradle-test,gradle-build,mvn-test,mvn-compile
risk: medium
---

# Java build gradle

## When to use
Use this skill for **Java Development** tasks involving: gradle, java build, dependency java.

## Triage first
Read the first Caused by line, verify nullability and resource closing paths across callers.

## Workflow
1. Run with --stacktrace.
2. Inspect dependencyInsight.
3. Align JDK and plugin versions.

## Watch out
Dynamic versions breaking builds.

## Guardrails
Never catch NullPointerException as control flow; always close streams via try-with-resources.

## Verify
Clean build from scratch.

## Recommended tools
gradle-test,gradle-build,mvn-test,mvn-compile
