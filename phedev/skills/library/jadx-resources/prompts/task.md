# Task Prompt — Jadx resources

Apply the **Jadx resources** (JADX) skill to: {task}

## Required discipline
- Triage: Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.
- Primary pitfall to check first: missing split resources.
- Guardrail: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- Tools to prefer: phedev analyze --jadx

## Steps
1. Map R ids to names.
2. Follow layouts to handlers.
3. Check raw assets.

## Done criteria
Ids resolve.
