---
name: apk-dependencies
description: Apk dependencies (APK Analysis) — list packages and native libs.
category: APK Analysis
keywords: third party sdk, apk libraries
aliases: apk dependencies, apk, aab, phan tich apk, bao mat apk, android audit
tools: phedev analyze
risk: high
---

# Apk dependencies

## When to use
Use this skill for **APK Analysis** tasks involving: third party sdk, apk libraries.

## Triage first
Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.

## Workflow
1. List packages and native libs.
2. Match known SDK prefixes.
3. Check versions when present.

## Watch out
Obfuscated SDKs missed.

## Guardrails
Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.

## Verify
Evidence per SDK.

## Recommended tools
phedev analyze
