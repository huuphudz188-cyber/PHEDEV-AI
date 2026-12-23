---
name: jadx-resources
description: Jadx resources (JADX) — map R ids to names.
category: JADX
keywords: jadx resources, strings.xml
aliases: jadx, decompile, dich nguoc apk, java decompile
tools: phedev analyze --jadx
risk: medium
---

# Jadx resources

## When to use
Use this skill for **JADX** tasks involving: jadx resources, strings.xml.

## Triage first
Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.

## Workflow
1. Map R ids to names.
2. Follow layouts to handlers.
3. Check raw assets.

## Watch out
Missing split resources.

## Guardrails
Never invent code for methods JADX failed to decompile—fall back to Smali evidence.

## Verify
Ids resolve.

## Recommended tools
phedev analyze --jadx
