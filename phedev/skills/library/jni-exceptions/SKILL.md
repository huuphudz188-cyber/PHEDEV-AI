---
name: jni-exceptions
description: Jni exceptions (JNI) — check after each call that can throw.
category: JNI
keywords: exceptioncheck, jni exception
aliases: jni exceptions, jni, native method, javap, registernatives, loi jni
tools: cmake-build,gradle-build
risk: high
---

# Jni exceptions

## When to use
Use this skill for **JNI** tasks involving: exceptioncheck, jni exception.

## Triage first
Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.

## Workflow
1. Check after each call that can throw.
2. Return immediately.
3. Translate native errors to Java.

## Watch out
Calling JNI with a pending exception.

## Guardrails
Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.

## Verify
Run with CheckJNI.

## Recommended tools
cmake-build,gradle-build
