---
name: apk-report
description: Apk report (APK Analysis) — state scope and hash.
category: APK Analysis
keywords: apk report, apk audit report
aliases: apk, aab, phan tich apk, bao mat apk, android audit
tools: phedev analyze
risk: high
---

# Apk report

## When to use
Use this skill for **APK Analysis** tasks involving: apk report, apk audit report.

## Triage first
Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.

## Workflow
1. State scope and hash.
2. Rank findings by evidence.
3. List what was not checked.

## Watch out
Heuristics reported as bugs.

## Guardrails
Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.

## Verify
Reader can reproduce each item.

## Recommended tools
phedev analyze
