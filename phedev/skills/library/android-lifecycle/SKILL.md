---
name: android-lifecycle
description: Android lifecycle (Android Development) — hold state in ViewModel.
category: Android Development
keywords: android lifecycle, configuration change, activity recreate
aliases: android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android lifecycle

## When to use
Use this skill for **Android Development** tasks involving: android lifecycle, configuration change, activity recreate.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Hold state in ViewModel.
2. Save small state in SavedStateHandle.
3. Release in matching callbacks.

## Watch out
Leaking an Activity in a singleton.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
Rotate and kill the process.

## Recommended tools
gradle-test,gradle-build,gradle-lint
