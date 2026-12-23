---
name: test-integration
description: Test integration (Testing) — use real components where cheap.
category: Testing
keywords: integration test
aliases: test integration, test, testing, kiem thu, unit test, coverage, mock
tools: pytest,unittest,npm-test,cargo-test,go-test
risk: low
---

# Test integration

## When to use
Use this skill for **Testing** tasks involving: integration test.

## Triage first
Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.

## Workflow
1. Use real components where cheap.
2. Isolate state per test.
3. Clean up.

## Watch out
Mocking the thing under test.

## Guardrails
Never mock the code under test or report mock results as end-to-end real verification.

## Verify
Runs from a clean checkout.

## Recommended tools
pytest,unittest,npm-test,cargo-test,go-test
