---
name: android-storage
description: Android storage (Android Development) — use app-specific dirs by default.
category: Android Development
keywords: scoped storage, mediastore
aliases: android storage, android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android storage

## When to use
Use this skill for **Android Development** tasks involving: scoped storage, mediastore.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Use app-specific dirs by default.
2. Use SAF for user files.
3. Persist URI grants.

## Watch out
Hardcoded /sdcard paths.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
Test on minSdk and target.

## Recommended tools
gradle-test,gradle-build,gradle-lint
