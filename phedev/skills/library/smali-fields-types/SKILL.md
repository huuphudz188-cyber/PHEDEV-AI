---
name: smali-fields-types
description: Smali fields types (Smali) — decode descriptors.
category: Smali
keywords: field descriptor, smali type
aliases: smali fields types, smali, baksmali, dalvik, opcode, register android
tools: find_symbols,search
risk: high
---

# Smali fields types

## When to use
Use this skill for **Smali** tasks involving: field descriptor, smali type.

## Triage first
Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.

## Workflow
1. Decode descriptors.
2. Distinguish static and instance.
3. Follow initialisers.

## Watch out
Array notation misread.

## Guardrails
Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.

## Verify
Matches decompiled view.

## Recommended tools
find_symbols,search
