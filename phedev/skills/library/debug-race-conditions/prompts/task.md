# Task Prompt — Debug race conditions

Apply the **Debug race conditions** (Debugging) skill to: {task}

## Required discipline
- Triage: Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.
- Primary pitfall to check first: sleep used as a fix.
- Guardrail: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- Tools to prefer: pytest,ruff,mypy,compile

## Steps
1. Map shared state.
2. Capture thread dumps.
3. Add deterministic synchronisation.

## Done criteria
Repeat thousands of runs.
