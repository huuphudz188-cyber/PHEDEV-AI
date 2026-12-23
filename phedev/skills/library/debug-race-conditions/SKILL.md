---
name: debug-race-conditions
description: Debug race conditions (Debugging) — map shared state.
category: Debugging
keywords: race condition, deadlock debug
aliases: debug race conditions, debug, sua loi, tim loi, nguyen nhan goc, crash, flaky, loi build
tools: pytest,ruff,mypy,compile
risk: low
---

# Debug race conditions

## When to use
Use this skill for **Debugging** tasks involving: race condition, deadlock debug.

## Triage first
Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.

## Workflow
1. Map shared state.
2. Capture thread dumps.
3. Add deterministic synchronisation.

## Watch out
Sleep used as a fix.

## Guardrails
Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.

## Verify
Repeat thousands of runs.

## Recommended tools
pytest,ruff,mypy,compile
