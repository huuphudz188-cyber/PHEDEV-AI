---
name: jni-signatures
description: Jni signatures (JNI) — compare Java declaration with native symbol.
category: JNI
keywords: unsatisfiedlinkerror, jni signature, registernatives
aliases: jni signatures, jni, native method, javap, loi jni
tools: cmake-build,gradle-build
risk: high
---

# Jni signatures

## When to use
Use this skill for **JNI** tasks involving: unsatisfiedlinkerror, jni signature, registernatives.

## Triage first
Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.

## Workflow
1. Compare Java declaration with native symbol.
2. Use extern C.
3. Verify with javap -s.

## Watch out
Obfuscation renaming native methods.

## Guardrails
Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.

## Verify
Library loads and method resolves.

## Recommended tools
cmake-build,gradle-build
