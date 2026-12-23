# Task Prompt — Debug logs

Apply the **Debug logs** (Debugging) skill to: {task}

## Required discipline
- Triage: Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.
- Primary pitfall to check first: fixing the last symptom.
- Guardrail: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- Tools to prefer: pytest,ruff,mypy,compile

## Steps
1. Find the first anomaly.
2. Correlate timestamps.
3. Add targeted context.

## Done criteria
Log shows corrected path.
