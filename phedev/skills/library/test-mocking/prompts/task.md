# Task Prompt — Test mocking

Apply the **Test mocking** (Testing) skill to: {task}

## Required discipline
- Triage: Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.
- Primary pitfall to check first: mocks reported as real verification.
- Guardrail: Never mock the code under test or report mock results as end-to-end real verification.
- Tools to prefer: pytest,unittest,npm-test,cargo-test,go-test

## Steps
1. Mock only external boundaries.
2. Assert meaningful calls.
3. Keep a real smoke test.

## Done criteria
Label mock and real suites.
