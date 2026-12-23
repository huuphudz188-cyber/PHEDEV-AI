---
name: apk-signing
description: Apk signing (APK Analysis) — verify with apksigner.
category: APK Analysis
keywords: apk signature, apksigner, v2 signing
aliases: apk signing, apk, aab, phan tich apk, bao mat apk, android audit
tools: phedev analyze
risk: high
---

# Apk signing

## When to use
Use this skill for **APK Analysis** tasks involving: apk signature, apksigner, v2 signing.

## Triage first
Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.

## Workflow
1. Verify with apksigner.
2. Record certificate digest.
3. Note schemes present.

## Watch out
Trusting META-INF alone.

## Guardrails
Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.

## Verify
Apksigner verify output.

## Recommended tools
phedev analyze
