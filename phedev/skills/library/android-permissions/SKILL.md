---
name: android-permissions
description: Android permissions (Android Development) — request at point of use.
category: Android Development
keywords: runtime permission, android permission
aliases: android permissions, android, app android, activity, compose, gradle android, loi android
tools: gradle-test,gradle-build,gradle-lint
risk: medium
---

# Android permissions

## When to use
Use this skill for **Android Development** tasks involving: runtime permission, android permission.

## Triage first
Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.

## Workflow
1. Request at point of use.
2. Handle permanent denial.
3. Check behaviour per targetSdk.

## Watch out
Assuming a grant persists.

## Guardrails
Respect runtime permissions and scoped storage; never block the UI thread.

## Verify
Test deny and revoke.

## Recommended tools
gradle-test,gradle-build,gradle-lint
