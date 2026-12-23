# Task Prompt — Android anr

Apply the **Android anr** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: runBlocking on main.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Pull the ANR trace.
2. Move disk and network off main.
3. Check lock waits from UI thread.

## Done criteria
StrictMode shows no violations.
