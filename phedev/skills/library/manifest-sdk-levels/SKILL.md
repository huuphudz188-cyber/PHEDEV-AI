---
name: manifest-sdk-levels
description: Manifest sdk levels (Manifest Analysis) — read both levels.
category: Manifest Analysis
keywords: minsdk, targetsdk
aliases: manifest sdk levels, manifest, androidmanifest, exported, deeplink, provider, quyen android
tools: phedev analyze
risk: medium
---

# Manifest sdk levels

## When to use
Use this skill for **Manifest Analysis** tasks involving: minsdk, targetsdk.

## Triage first
Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.

## Workflow
1. Read both levels.
2. Map behaviour changes.
3. Guard newer APIs.

## Watch out
Compile success assumed safe.

## Guardrails
Watch implicit exports on older targetSdk and debug flags leaking into release builds.

## Verify
Run on minSdk.

## Recommended tools
phedev analyze
