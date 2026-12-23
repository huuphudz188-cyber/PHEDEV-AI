# Task Prompt — Jadx kotlin output

Apply the **Jadx kotlin output** (JADX) skill to: {task}

## Required discipline
- Triage: Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.
- Primary pitfall to check first: reading generated code as intent.
- Guardrail: Never invent code for methods JADX failed to decompile—fall back to Smali evidence.
- Tools to prefer: phedev analyze --jadx

## Steps
1. Recognise synthetic classes.
2. Follow coroutine state machines.
3. Use metadata names carefully.

## Done criteria
Behaviour confirmed in smali.
