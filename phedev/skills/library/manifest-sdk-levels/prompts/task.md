# Task Prompt — Manifest sdk levels

Apply the **Manifest sdk levels** (Manifest Analysis) skill to: {task}

## Required discipline
- Triage: Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.
- Primary pitfall to check first: compile success assumed safe.
- Guardrail: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- Tools to prefer: phedev analyze

## Steps
1. Read both levels.
2. Map behaviour changes.
3. Guard newer APIs.

## Done criteria
Run on minSdk.
