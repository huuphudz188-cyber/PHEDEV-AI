# Task Prompt — Test coverage

Apply the **Test coverage** (Testing) skill to: {task}

## Required discipline
- Triage: Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.
- Primary pitfall to check first: chasing a percentage.
- Guardrail: Never mock the code under test or report mock results as end-to-end real verification.
- Tools to prefer: pytest,unittest,npm-test,cargo-test,go-test

## Steps
1. Measure branches.
2. Target risky paths.
3. Review uncovered errors.

## Done criteria
New tests catch injected faults.
