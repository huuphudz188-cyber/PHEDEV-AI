---
name: android-anr
description: Android anr (Android Development) — pull the ANR trace.
category: Android Development
keywords: anr, main thread, ui freeze
aliases: android anr, android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android anr

## When to use
Use this skill for **Android Development** tasks involving: anr, main thread, ui freeze.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Pull the ANR trace.
2. Move disk and network off main.
3. Check lock waits from UI thread.

## Watch out
RunBlocking on main.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
StrictMode shows no violations.

## Recommended tools
gradle-test,gradle-build,gradle-lint
