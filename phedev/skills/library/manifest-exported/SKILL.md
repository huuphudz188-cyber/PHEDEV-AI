---
name: manifest-exported
description: Manifest exported (Manifest Analysis) — list exported components.
category: Manifest Analysis
keywords: exported component, android exported
aliases: manifest exported, manifest, androidmanifest, exported, deeplink, provider, quyen android
tools: phedev analyze
risk: medium
---

# Manifest exported

## When to use
Use this skill for **Manifest Analysis** tasks involving: exported component, android exported.

## Triage first
Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.

## Workflow
1. List exported components.
2. Check permission guards.
3. Review intent input handling.

## Watch out
Implicit export via intent filter on old targets.

## Guardrails
Watch implicit exports on older targetSdk and debug flags leaking into release builds.

## Verify
Adb launch on a test device.

## Recommended tools
phedev analyze
