---
name: jadx-cli
description: Jadx cli (JADX) — run with a fresh output dir.
category: JADX
keywords: jadx, decompile apk
aliases: jadx cli, decompile, dich nguoc apk, java decompile
tools: phedev analyze --jadx
risk: medium
---

# Jadx cli

## When to use
Use this skill for **JADX** tasks involving: jadx, decompile apk.

## Triage first
Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.

## Workflow
1. Run with a fresh output dir.
2. Record the version.
3. Read the error summary.

## Watch out
Partial output treated as complete.

## Guardrails
Never invent code for methods JADX failed to decompile—fall back to Smali evidence.

## Verify
Count sources and errors.

## Recommended tools
phedev analyze --jadx
