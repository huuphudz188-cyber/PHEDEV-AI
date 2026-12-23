# Task Prompt — Android permissions

Apply the **Android permissions** (Android Development) skill to: {task}

## Required discipline
- Triage: Check AndroidManifest.xml, build.gradle(.kts), minSdk/targetSdk, lifecycle callbacks, and main-thread IO.
- Primary pitfall to check first: assuming a grant persists.
- Guardrail: Respect runtime permissions and scoped storage; never block the UI thread.
- Tools to prefer: gradle-test,gradle-build,gradle-lint

## Steps
1. Request at point of use.
2. Handle permanent denial.
3. Check behaviour per targetSdk.

## Done criteria
Test deny and revoke.
