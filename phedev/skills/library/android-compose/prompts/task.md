# Task Prompt — Android compose

Apply the **Android compose** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: allocating state without remember.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Hoist state.
2. Keep composables side-effect free.
3. Use stable keys in lists.

## Done criteria
Inspect recomposition counts.
