# Task Prompt — Debug bisect

Apply the **Debug bisect** (Debugging) skill to: {task}

## Required discipline
- Triage: Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.
- Primary pitfall to check first: flaky test misleading bisect.
- Guardrail: Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.
- Tools to prefer: pytest,ruff,mypy,compile

## Steps
1. Define a pass-fail script.
2. Bisect history.
3. Inspect the culprit diff.

## Done criteria
Revert proves cause.
