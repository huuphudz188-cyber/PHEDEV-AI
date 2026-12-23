---
name: test-fuzzing
description: Test fuzzing (Testing) — define invariants.
category: Testing
keywords: fuzz, property based
aliases: test fuzzing, test, testing, kiem thu, unit test, integration test, coverage, mock
tools: pytest,unittest,npm-test,cargo-test,go-test
risk: low
---

# Test fuzzing

## When to use
Use this skill for **Testing** tasks involving: fuzz, property based.

## Triage first
Identify the public behavior contract, boundary values, failure modes, and what external boundaries to isolate.

## Workflow
1. Define invariants.
2. Generate malformed input.
3. Save failing seeds.

## Watch out
No size limits.

## Guardrails
Never mock the code under test or report mock results as end-to-end real verification.

## Verify
Crash reproduces from the seed.

## Recommended tools
pytest,unittest,npm-test,cargo-test,go-test
