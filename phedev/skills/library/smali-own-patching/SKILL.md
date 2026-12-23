---
name: smali-own-patching
description: Smali own patching (Smali) — patch only apps you own.
category: Smali
keywords: edit smali, rebuild own apk
aliases: smali own patching, smali, baksmali, dalvik, opcode, register android
tools: find_symbols,search
risk: high
---

# Smali own patching

## When to use
Use this skill for **Smali** tasks involving: edit smali, rebuild own apk.

## Triage first
Track local vs parameter registers (p0 = this in instance methods), wide pairs, invoke kinds, and try/catch ranges.

## Workflow
1. Patch only apps you own.
2. Keep register counts valid.
3. Rebuild and sign with your key.

## Watch out
Verifier errors on device.

## Guardrails
Only patch apps the user owns; preserve register counts and re-sign cleanly after rebuilding.

## Verify
App starts and logs are clean.

## Recommended tools
find_symbols,search
