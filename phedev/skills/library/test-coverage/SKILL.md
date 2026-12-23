---
name: test-coverage
description: Test coverage (Testing) — measure branches.
category: Testing
keywords: coverage, untested code
aliases: test coverage, test, testing, kiem thu, unit test, integration test, mock
tools: pytest,unittest,npm-test,cargo-test,go-test
risk: low
---

# Test coverage

## When to use
Use this skill for **Testing** tasks involving: coverage, untested code.

## Triage first
Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.

## Workflow
1. Measure branches.
2. Target risky paths.
3. Review uncovered errors.

## Watch out
Chasing a percentage.

## Guardrails
Never mock the code under test or report mock results as end-to-end real verification.

## Verify
New tests catch injected faults.

## Recommended tools
pytest,unittest,npm-test,cargo-test,go-test
