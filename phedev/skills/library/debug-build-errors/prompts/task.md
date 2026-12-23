# Task Prompt — Debug build errors

Apply the **Debug build errors** (Debugging) skill to: {task}

## Required discipline
- Triage: Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.
- Primary pitfall to check first: chasing cascading errors.
- Guardrail: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- Tools to prefer: pytest,ruff,mypy,compile

## Steps
1. Read the first error.
2. Check versions and environment.
3. Rebuild clean once.

## Done criteria
Clean build passes.
