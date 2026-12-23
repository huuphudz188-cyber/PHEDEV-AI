# Task Prompt — Android storage

Apply the **Android storage** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: hardcoded /sdcard paths.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Use app-specific dirs by default.
2. Use SAF for user files.
3. Persist URI grants.

## Done criteria
Test on minSdk and target.
