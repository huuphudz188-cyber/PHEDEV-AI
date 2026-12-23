---
name: debug-bisect
description: Debug bisect (Debugging) — define a pass-fail script.
category: Debugging
keywords: git bisect, regression
aliases: debug bisect, debug, sua loi, tim loi, nguyen nhan goc, crash, flaky, loi build
tools: pytest,ruff,mypy,compile
risk: low
---

# Debug bisect

## When to use
Use this skill for **Debugging** tasks involving: git bisect, regression.

## Triage first
Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.

## Workflow
1. Define a pass-fail script.
2. Bisect history.
3. Inspect the culprit diff.

## Watch out
Flaky test misleading bisect.

## Guardrails
Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.

## Verify
Revert proves cause.

## Recommended tools
pytest,ruff,mypy,compile
