---
name: smali-control-flow
description: Smali control flow (Smali) — label basic blocks.
category: Smali
keywords: smali if, goto, switch
aliases: smali control flow, smali, baksmali, dalvik, opcode, register android
tools: find_symbols,search
risk: high
---

# Smali control flow

## When to use
Use this skill for **Smali** tasks involving: smali if, goto, switch.

## Triage first
Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.

## Workflow
1. Label basic blocks.
2. Follow try-catch ranges.
3. Reconstruct conditions.

## Watch out
Inverted branch meaning.

## Guardrails
Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.

## Verify
Pseudocode covers all paths.

## Recommended tools
find_symbols,search
