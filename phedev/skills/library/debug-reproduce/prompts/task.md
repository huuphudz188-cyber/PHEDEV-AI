# Task Prompt — Debug reproduce

Apply the **Debug reproduce** (Debugging) skill to: {task}

## Required discipline
- Triage: Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.
- Primary pitfall to check first: changing code before reproducing.
- Guardrail: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- Tools to prefer: pytest,ruff,mypy,compile

## Steps
1. Record exact inputs and versions.
2. Shrink the case.
3. Fix randomness seeds.

## Done criteria
Fails reliably before the fix.
