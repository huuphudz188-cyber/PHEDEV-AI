# Task Prompt — Android logcat

Apply the **Android logcat** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: reading only the top frame.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Filter by process.
2. Locate Caused by.
3. Deobfuscate with the mapping file.

## Done criteria
Reproduce on the same build.
