# Task Prompt — Test fuzzing

Apply the **Test fuzzing** (Testing) skill to: {task}

## Required discipline
- Triage: Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.
- Primary pitfall to check first: no size limits.
- Guardrail: Never mock the code under test or report mock results as end-to-end real verification.
- Tools to prefer: pytest,unittest,npm-test,cargo-test,go-test

## Steps
1. Define invariants.
2. Generate malformed input.
3. Save failing seeds.

## Done criteria
Crash reproduces from the seed.
