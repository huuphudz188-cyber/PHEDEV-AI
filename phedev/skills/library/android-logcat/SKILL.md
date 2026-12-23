---
name: android-logcat
description: Android logcat (Android Development) — filter by process.
category: Android Development
keywords: logcat, android crash
aliases: android logcat, android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android logcat

## When to use
Use this skill for **Android Development** tasks involving: logcat, android crash.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Filter by process.
2. Locate Caused by.
3. Deobfuscate with the mapping file.

## Watch out
Reading only the top frame.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
Reproduce on the same build.

## Recommended tools
gradle-test,gradle-build,gradle-lint
