# Task Prompt — Jadx failed methods

Apply the **Jadx failed methods** (JADX) skill to: {task}

## Required discipline
- Triage: Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.
- Primary pitfall to check first: filling gaps by guesswork.
- Guardrail: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- Tools to prefer: phedev analyze --jadx

## Steps
1. Read the fallback output.
2. Check smali for that method.
3. Do not invent the body.

## Done criteria
Claims match smali.
