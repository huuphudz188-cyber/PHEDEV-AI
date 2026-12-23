# Task Prompt — Apk structure

Apply the **Apk structure** (APK Analysis) skill to: {task}

## Required discipline
- Triage: Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.
- Primary pitfall to check first: analysing only the base split.
- Guardrail: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- Tools to prefer: phedev analyze

## Steps
1. List entries.
2. Identify dex, resources and native libs.
3. Check split APKs.

## Done criteria
Inventory matches the archive.
