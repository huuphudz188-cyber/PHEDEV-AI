---
name: manifest-flags
description: Manifest flags (Manifest Analysis) — check release build manifest.
category: Manifest Analysis
keywords: debuggable, allowbackup
aliases: manifest flags, manifest, androidmanifest, exported, deeplink, provider, quyen android
tools: phedev analyze
risk: medium
---

# Manifest flags

## When to use
Use this skill for **Manifest Analysis** tasks involving: debuggable, allowbackup.

## Triage first
Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.

## Workflow
1. Check release build manifest.
2. Review backup rules.
3. Disable debug flags.

## Watch out
Inspecting the debug variant.

## Guardrails
Watch implicit exports on older targetSdk and debug flags leaking into release builds.

## Verify
Merged manifest confirms.

## Recommended tools
phedev analyze
