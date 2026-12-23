---
name: jadx-navigation
description: Jadx navigation (JADX) — start from manifest components.
category: JADX
keywords: find usages, cross reference
aliases: jadx navigation, jadx, decompile, dich nguoc apk, java decompile
tools: phedev analyze --jadx
risk: medium
---

# Jadx navigation

## When to use
Use this skill for **JADX** tasks involving: find usages, cross reference.

## Triage first
Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.

## Workflow
1. Start from manifest components.
2. Follow callers.
3. Search string constants.

## Watch out
Reflection hiding edges.

## Guardrails
Never invent code for methods JADX failed to decompile—fall back to Smali evidence.

## Verify
Trace ends at an entry point.

## Recommended tools
phedev analyze --jadx
