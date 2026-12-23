---
name: jadx-failed-methods
description: Jadx failed methods (JADX) — read the fallback output.
category: JADX
keywords: jadx error, method not decompiled
aliases: jadx failed methods, jadx, decompile, dich nguoc apk, java decompile
tools: phedev analyze --jadx
risk: medium
---

# Jadx failed methods

## When to use
Use this skill for **JADX** tasks involving: jadx error, method not decompiled.

## Triage first
Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.

## Workflow
1. Read the fallback output.
2. Check smali for that method.
3. Do not invent the body.

## Watch out
Filling gaps by guesswork.

## Guardrails
Never invent code for methods JADX failed to decompile—fall back to Smali evidence.

## Verify
Claims match smali.

## Recommended tools
phedev analyze --jadx
