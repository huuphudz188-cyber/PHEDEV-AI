# Task Prompt — Jadx cli

Apply the **Jadx cli** (JADX) skill to: {task}

## Required discipline
- Triage: Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.
- Primary pitfall to check first: partial output treated as complete.
- Guardrail: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- Tools to prefer: phedev analyze --jadx

## Steps
1. Run with a fresh output dir.
2. Record the version.
3. Read the error summary.

## Done criteria
Count sources and errors.
