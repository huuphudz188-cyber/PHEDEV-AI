# Task Prompt — Test unit

Apply the **Test unit** (Testing) skill to: {task}

## Required discipline
- Triage: Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.
- Primary pitfall to check first: asserting implementation details.
- Guardrail: Never mock the code under test or report mock results as end-to-end real verification.
- Tools to prefer: pytest,unittest,npm-test,cargo-test,go-test

## Steps
1. Test behaviour through public API.
2. Cover boundaries.
3. Keep tests independent.

## Done criteria
Test fails when code is broken.
