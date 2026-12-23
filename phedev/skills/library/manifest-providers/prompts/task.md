# Task Prompt — Manifest providers

Apply the **Manifest providers** (Manifest Analysis) skill to: {task}

## Required discipline
- Triage: Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.
- Primary pitfall to check first: root-path in provider paths.
- Guardrail: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- Tools to prefer: phedev analyze

## Steps
1. Check exported and grants.
2. Restrict FileProvider paths.
3. Parameterise queries.

## Done criteria
Query from another app.
