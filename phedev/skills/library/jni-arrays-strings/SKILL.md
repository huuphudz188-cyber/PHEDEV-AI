---
name: jni-arrays-strings
description: Jni arrays strings (JNI) — check null and length.
category: JNI
keywords: jbytearray, jstring, getstringutfchars
aliases: jni arrays strings, jni, native method, javap, registernatives, loi jni
tools: cmake-build,gradle-build
risk: high
---

# Jni arrays strings

## When to use
Use this skill for **JNI** tasks involving: jbytearray, jstring, getstringutfchars.

## Triage first
Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.

## Workflow
1. Check null and length.
2. Release every acquired pointer.
3. Use region copies for small data.

## Watch out
Modified UTF-8 differs from UTF-8.

## Guardrails
Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.

## Verify
Test non-BMP characters.

## Recommended tools
cmake-build,gradle-build
