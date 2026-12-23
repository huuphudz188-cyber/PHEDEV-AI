---
name: manifest-providers
description: Manifest providers (Manifest Analysis) — check exported and grants.
category: Manifest Analysis
keywords: content provider, fileprovider
aliases: manifest providers, manifest, androidmanifest, exported, deeplink, provider, quyen android
tools: phedev analyze
risk: medium
---

# Manifest providers

## When to use
Use this skill for **Manifest Analysis** tasks involving: content provider, fileprovider.

## Triage first
Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.

## Workflow
1. Check exported and grants.
2. Restrict FileProvider paths.
3. Parameterise queries.

## Watch out
Root-path in provider paths.

## Guardrails
Watch implicit exports on older targetSdk and debug flags leaking into release builds.

## Verify
Query from another app.

## Recommended tools
phedev analyze
