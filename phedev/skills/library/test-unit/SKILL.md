---
name: test-unit
description: Test unit (Testing) — test behaviour through public API.
category: Testing
keywords: unit test, pytest
aliases: test unit, test, testing, kiem thu, integration test, coverage, mock
tools: pytest,unittest,npm-test,cargo-test,go-test
risk: low
---

# Test unit

## When to use
Use this skill for **Testing** tasks involving: unit test, pytest.

## Triage first
Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.

## Workflow
1. Test behaviour through public API.
2. Cover boundaries.
3. Keep tests independent.

## Watch out
Asserting implementation details.

## Guardrails
Never mock the code under test or report mock results as end-to-end real verification.

## Verify
Test fails when code is broken.

## Recommended tools
pytest,unittest,npm-test,cargo-test,go-test
