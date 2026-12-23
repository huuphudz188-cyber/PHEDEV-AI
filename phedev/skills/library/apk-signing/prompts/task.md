# Task Prompt — Apk signing

Apply the **Apk signing** (APK Analysis) skill to: {task}

## Required discipline
- Triage: Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.
- Primary pitfall to check first: trusting META-INF alone.
- Guardrail: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- Tools to prefer: phedev analyze

## Steps
1. Verify with apksigner.
2. Record certificate digest.
3. Note schemes present.

## Done criteria
Apksigner verify output.
