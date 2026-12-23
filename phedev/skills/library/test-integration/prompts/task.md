# Task Prompt — Test integration

Apply the **Test integration** (Testing) skill to: {task}

## Required discipline
- Triage: Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.
- Primary pitfall to check first: mocking the thing under test.
- Guardrail: Never mock the code under test or report mock results as end-to-end real verification.
- Tools to prefer: pytest,unittest,npm-test,cargo-test,go-test

## Steps
1. Use real components where cheap.
2. Isolate state per test.
3. Clean up.

## Done criteria
Runs from a clean checkout.
