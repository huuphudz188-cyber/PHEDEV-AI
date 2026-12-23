---
name: manifest-deeplinks
description: Manifest deeplinks (Manifest Analysis) — list schemes and hosts.
category: Manifest Analysis
keywords: deep link, intent filter, app links
aliases: manifest deeplinks, manifest, androidmanifest, exported, deeplink, provider, quyen android
tools: phedev analyze
risk: medium
---

# Manifest deeplinks

## When to use
Use this skill for **Manifest Analysis** tasks involving: deep link, intent filter, app links.

## Triage first
Inspect merged release manifest flags, exported components, intent-filter schemes/hosts, and FileProvider paths.

## Workflow
1. List schemes and hosts.
2. Validate parameters.
3. Check autoVerify.

## Watch out
Trusting link parameters.

## Guardrails
Watch implicit exports on older targetSdk and debug flags leaking into release builds.

## Verify
Send malformed links.

## Recommended tools
phedev analyze
