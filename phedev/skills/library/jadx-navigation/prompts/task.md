# Task Prompt — Jadx navigation

Apply the **Jadx navigation** (JADX) skill to: {task}

## Required discipline
- Triage: Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.
- Primary pitfall to check first: reflection hiding edges.
- Guardrail: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- Tools to prefer: phedev analyze --jadx

## Steps
1. Start from manifest components.
2. Follow callers.
3. Search string constants.

## Done criteria
Trace ends at an entry point.
