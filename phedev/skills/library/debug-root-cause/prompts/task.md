# Task Prompt — Debug root cause

Apply the **Debug root cause** (Debugging) skill to: {task}

## Required discipline
- Triage: Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.
- Primary pitfall to check first: stopping at the trigger.
- Guardrail: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- Tools to prefer: pytest,ruff,mypy,compile

## Steps
1. State hypotheses.
2. Design a test that could refute each.
3. Fix the cause.

## Done criteria
Regression test added.
