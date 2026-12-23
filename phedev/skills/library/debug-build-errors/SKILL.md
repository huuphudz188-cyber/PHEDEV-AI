---
name: debug-build-errors
description: Debug build errors (Debugging) — read the first error.
category: Debugging
keywords: build error, compile error, lỗi build
aliases: debug build errors, debug, sua loi, tim loi, nguyen nhan goc, crash, flaky, loi build
tools: pytest,ruff,mypy,compile
risk: low
---

# Debug build errors

## When to use
Use this skill for **Debugging** tasks involving: build error, compile error, lỗi build.

## Triage first
Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.

## Workflow
1. Read the first error.
2. Check versions and environment.
3. Rebuild clean once.

## Watch out
Chasing cascading errors.

## Guardrails
Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.

## Verify
Clean build passes.

## Recommended tools
pytest,ruff,mypy,compile
