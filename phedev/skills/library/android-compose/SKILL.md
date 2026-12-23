---
name: android-compose
description: Android compose (Android Development) — hoist state.
category: Android Development
keywords: jetpack compose, recomposition
aliases: android compose, android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android compose

## When to use
Use this skill for **Android Development** tasks involving: jetpack compose, recomposition.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Hoist state.
2. Keep composables side-effect free.
3. Use stable keys in lists.

## Watch out
Allocating state without remember.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
Inspect recomposition counts.

## Recommended tools
gradle-test,gradle-build,gradle-lint
