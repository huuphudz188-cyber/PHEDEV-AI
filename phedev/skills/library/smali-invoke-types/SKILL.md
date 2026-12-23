---
name: smali-invoke-types
description: Smali invoke types (Smali) — identify invoke kind.
category: Smali
keywords: invoke-virtual, invoke-static
aliases: smali invoke types, smali, baksmali, dalvik, opcode, register android
tools: find_symbols,search
risk: high
---

# Smali invoke types

## When to use
Use this skill for **Smali** tasks involving: invoke-virtual, invoke-static.

## Triage first
Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.

## Workflow
1. Identify invoke kind.
2. Read the descriptor.
3. Map arguments to registers.

## Watch out
Interface versus virtual confusion.

## Guardrails
Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.

## Verify
Descriptor matches target.

## Recommended tools
find_symbols,search
