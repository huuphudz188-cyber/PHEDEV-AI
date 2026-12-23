# Task Prompt — Git recovery

Apply the **Git recovery** (Git) skill to: {task}

## Required discipline
- Triage: Inspect status/diff/conflict markers and understand intent on both sides before modifying history.
- Primary pitfall to check first: running gc too early.
- Guardrail: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- Tools to prefer: search,pytest

## Steps
1. Stop writing.
2. Find the hash in reflog.
3. Branch from it.

## Done criteria
Recovered files match.
