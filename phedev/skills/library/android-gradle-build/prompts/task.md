# Task Prompt — Android gradle build

Apply the **Android gradle build** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: cleaning repeatedly without reading logs.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Find the first error.
2. Match AGP, Gradle and JDK.
3. Check manifest merger output.

## Done criteria
AssembleDebug succeeds.
