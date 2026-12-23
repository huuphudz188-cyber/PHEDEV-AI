# Task Prompt — Manifest flags

Apply the **Manifest flags** (Manifest Analysis) skill to: {task}

## Required discipline
- Triage: Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.
- Primary pitfall to check first: inspecting the debug variant.
- Guardrail: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- Tools to prefer: phedev analyze

## Steps
1. Check release build manifest.
2. Review backup rules.
3. Disable debug flags.

## Done criteria
Merged manifest confirms.
