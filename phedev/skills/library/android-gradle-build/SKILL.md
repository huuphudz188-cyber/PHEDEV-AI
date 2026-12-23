---
name: android-gradle-build
description: Android gradle build (Android Development) — find the first error.
category: Android Development
keywords: android build failed, agp, aapt error
aliases: android gradle build, android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android gradle build

## When to use
Use this skill for **Android Development** tasks involving: android build failed, agp, aapt error.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Find the first error.
2. Match AGP, Gradle and JDK.
3. Check manifest merger output.

## Watch out
Cleaning repeatedly without reading logs.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
AssembleDebug succeeds.

## Recommended tools
gradle-test,gradle-build,gradle-lint
