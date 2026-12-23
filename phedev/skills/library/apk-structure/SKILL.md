---
name: apk-structure
description: Apk structure (APK Analysis) — list entries.
category: APK Analysis
keywords: apk structure, aab
aliases: apk, phan tich apk, bao mat apk, android audit
tools: phedev analyze
risk: high
---

# Apk structure

## When to use
Use this skill for **APK Analysis** tasks involving: apk structure, aab.

## Triage first
Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.

## Workflow
1. List entries.
2. Identify dex, resources and native libs.
3. Check split APKs.

## Watch out
Analysing only the base split.

## Guardrails
Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.

## Verify
Inventory matches the archive.

## Recommended tools
phedev analyze
