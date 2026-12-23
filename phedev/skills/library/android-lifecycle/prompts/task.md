# Task Prompt — Android lifecycle

Apply the **Android lifecycle** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: leaking an Activity in a singleton.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Hold state in ViewModel.
2. Save small state in SavedStateHandle.
3. Release in matching callbacks.

## Done criteria
Rotate and kill the process.
