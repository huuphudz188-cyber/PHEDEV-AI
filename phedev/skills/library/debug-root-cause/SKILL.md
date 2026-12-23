---
name: debug-root-cause
description: Debug root cause (Debugging) — state hypotheses.
category: Debugging
keywords: root cause, why does it fail
aliases: debug root cause, debug, sua loi, tim loi, nguyen nhan goc, crash, flaky, loi build
tools: pytest,ruff,mypy,compile
risk: low
---

# Debug root cause

## When to use
Use this skill for **Debugging** tasks involving: root cause, why does it fail.

## Triage first
Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.

## Workflow
1. State hypotheses.
2. Design a test that could refute each.
3. Fix the cause.

## Watch out
Stopping at the trigger.

## Guardrails
Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.

## Verify
Regression test added.

## Recommended tools
pytest,ruff,mypy,compile
