---
name: apk-network-config
description: Apk network config (APK Analysis) — read manifest flag and XML config.
category: APK Analysis
keywords: network security config, cleartext
aliases: apk network config, apk, aab, phan tich apk, bao mat apk, android audit
tools: phedev analyze
risk: high
---

# Apk network config

## When to use
Use this skill for **APK Analysis** tasks involving: network security config, cleartext.

## Triage first
Record SHA-256, package, SDK levels, archive layout, signatures, DEX components, and network config first.

## Workflow
1. Read manifest flag and XML config.
2. Check trust anchors.
3. Note debug overrides.

## Watch out
Ignoring per-domain rules.

## Guardrails
Clearly label heuristic findings as leads rather than confirmed exploits; do not extract live secrets.

## Verify
Resolved policy per domain.

## Recommended tools
phedev analyze
