---
name: smali-registers
description: Smali registers (Smali) — tell locals from parameters.
category: Smali
keywords: smali, register, dalvik
aliases: smali registers, baksmali, opcode, register android
tools: find_symbols,search
risk: high
---

# Smali registers

## When to use
Use this skill for **Smali** tasks involving: smali, register, dalvik.

## Triage first
Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.

## Workflow
1. Tell locals from parameters.
2. Track wide pairs.
3. Follow move-result.

## Watch out
P0 is this in instance methods.

## Guardrails
Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.

## Verify
Assembler verifies.

## Recommended tools
find_symbols,search
