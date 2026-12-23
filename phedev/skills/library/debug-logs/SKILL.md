---
name: debug-logs
description: Debug logs (Debugging) — find the first anomaly.
category: Debugging
keywords: log analysis, stack trace
aliases: debug logs, debug, sua loi, tim loi, nguyen nhan goc, crash, flaky, loi build
tools: pytest,ruff,mypy,compile
risk: low
---

# Debug logs

## When to use
Use this skill for **Debugging** tasks involving: log analysis, stack trace.

## Triage first
Reproduce reliably first, narrow inputs, isolate the earliest real error, test one hypothesis at a time.

## Workflow
1. Find the first anomaly.
2. Correlate timestamps.
3. Add targeted context.

## Watch out
Fixing the last symptom.

## Guardrails
Never change multiple unrelated variables before reproducing or claim fixed without rerunning the check.

## Verify
Log shows corrected path.

## Recommended tools
pytest,ruff,mypy,compile
