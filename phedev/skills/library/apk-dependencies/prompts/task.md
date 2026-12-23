# Task Prompt — Apk dependencies

Apply the **Apk dependencies** (APK Analysis) skill to: {task}

## Required discipline
- Triage: Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.
- Primary pitfall to check first: obfuscated SDKs missed.
- Guardrail: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- Tools to prefer: phedev analyze

## Steps
1. List packages and native libs.
2. Match known SDK prefixes.
3. Check versions when present.

## Done criteria
Evidence per SDK.
