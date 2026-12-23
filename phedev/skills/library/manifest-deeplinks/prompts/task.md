# Task Prompt — Manifest deeplinks

Apply the **Manifest deeplinks** (Manifest Analysis) skill to: {task}

## Required discipline
- Triage: Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.
- Primary pitfall to check first: trusting link parameters.
- Guardrail: Watch implicit exports on older targetSdk and debug flags leaking into release builds.
- Tools to prefer: phedev analyze

## Steps
1. List schemes and hosts.
2. Validate parameters.
3. Check autoVerify.

## Done criteria
Send malformed links.
