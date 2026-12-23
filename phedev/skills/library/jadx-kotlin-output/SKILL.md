---
name: jadx-kotlin-output
description: Jadx kotlin output (JADX) — recognise synthetic classes.
category: JADX
keywords: decompiled kotlin, metadata
aliases: jadx kotlin output, jadx, decompile, dich nguoc apk, java decompile
tools: phedev analyze --jadx
risk: medium
---

# Jadx kotlin output

## When to use
Use this skill for **JADX** tasks involving: decompiled kotlin, metadata.

## Triage first
Use a fresh output directory, log JADX version and failed method count, navigate from manifest components.

## Workflow
1. Recognise synthetic classes.
2. Follow coroutine state machines.
3. Use metadata names carefully.

## Watch out
Reading generated code as intent.

## Guardrails
Never invent code for methods JADX failed to decompile—fall back to Smali evidence.

## Verify
Behaviour confirmed in smali.

## Recommended tools
phedev analyze --jadx
