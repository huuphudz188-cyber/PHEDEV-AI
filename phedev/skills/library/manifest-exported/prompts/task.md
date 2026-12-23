# Task Prompt — Manifest exported

Apply the **Manifest exported** (Manifest Analysis) skill to: {task}

## Required discipline
- Triage: Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.
- Primary pitfall to check first: implicit export via intent filter on old targets.
- Guardrail: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- Tools to prefer: phedev analyze

## Steps
1. List exported components.
2. Check permission guards.
3. Review intent input handling.

## Done criteria
Adb launch on a test device.
