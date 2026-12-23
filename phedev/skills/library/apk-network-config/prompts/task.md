# Task Prompt — Apk network config

Apply the **Apk network config** (APK Analysis) skill to: {task}

## Required discipline
- Triage: Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.
- Primary pitfall to check first: ignoring per-domain rules.
- Guardrail: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- Tools to prefer: phedev analyze

## Steps
1. Read manifest flag and XML config.
2. Check trust anchors.
3. Note debug overrides.

## Done criteria
Resolved policy per domain.
