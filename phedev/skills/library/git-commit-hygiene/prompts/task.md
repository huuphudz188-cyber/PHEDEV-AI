# Task Prompt — Git commit hygiene

Apply the **Git commit hygiene** (Git) skill to: {task}

## Required discipline
- Triage: Inspect status/diff/conflict markers and understand intent on both sides before modifying history.
- Primary pitfall to check first: committing secrets.
- Guardrail: Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.
- Tools to prefer: search,pytest

## Steps
1. Review the staged diff.
2. Explain why.
3. Exclude generated files.

## Done criteria
Git diff --cached reviewed.
