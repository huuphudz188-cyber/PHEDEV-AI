---
name: jni-references
description: Jni references (JNI) — delete local refs in loops.
category: JNI
keywords: local reference, global reference, jni leak
aliases: jni references, jni, native method, javap, registernatives, loi jni
tools: cmake-build,gradle-build
risk: high
---

# Jni references

## When to use
Use this skill for **JNI** tasks involving: local reference, global reference, jni leak.

## Triage first
Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.

## Workflow
1. Delete local refs in loops.
2. Pair NewGlobalRef with delete.
3. Never cache local refs.

## Watch out
Reference table overflow.

## Guardrails
Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.

## Verify
Loop thousands of times.

## Recommended tools
cmake-build,gradle-build
