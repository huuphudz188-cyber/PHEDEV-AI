---
name: test-mocking
description: Test mocking (Testing) — mock only external boundaries.
category: Testing
keywords: mock, stub, fake
aliases: test mocking, test, testing, kiem thu, unit test, integration test, coverage
tools: pytest,unittest,npm-test,cargo-test,go-test
risk: low
---

# Test mocking

## When to use
Use this skill for **Testing** tasks involving: mock, stub, fake.

## Triage first
Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.

## Workflow
1. Mock only external boundaries.
2. Assert meaningful calls.
3. Keep a real smoke test.

## Watch out
Mocks reported as real verification.

## Guardrails
Never mock the code under test or report mock results as end-to-end real verification.

## Verify
Label mock and real suites.

## Recommended tools
pytest,unittest,npm-test,cargo-test,go-test
