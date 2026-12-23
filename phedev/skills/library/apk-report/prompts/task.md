# Task Prompt — Apk report

Apply the **Apk report** (APK Analysis) skill to: {task}

## Required discipline
- Triage: Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.
- Primary pitfall to check first: heuristics reported as bugs.
- Guardrail: Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.
- Tools to prefer: phedev analyze

## Steps
1. State scope and hash.
2. Rank findings by evidence.
3. List what was not checked.

## Done criteria
Reader can reproduce each item.
