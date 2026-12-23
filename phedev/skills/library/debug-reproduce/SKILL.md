---
name: debug-reproduce
description: Debug reproduce (Debugging) — record exact inputs and versions.
category: Debugging
keywords: reproduce, intermittent, flaky
aliases: debug reproduce, debug, sua loi, tim loi, nguyen nhan goc, crash, loi build
tools: pytest,ruff,mypy,compile
risk: low
---

# Debug reproduce

## When to use
Use this skill for **Debugging** tasks involving: reproduce, intermittent, flaky.

## Triage first
Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.

## Workflow
1. Record exact inputs and versions.
2. Shrink the case.
3. Fix randomness seeds.

## Watch out
Changing code before reproducing.

## Guardrails
Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.

## Verify
Fails reliably before the fix.

## Recommended tools
pytest,ruff,mypy,compile
