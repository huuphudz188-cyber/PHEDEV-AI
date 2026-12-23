---
name: jni-threading
description: Jni threading (JNI) — cache JavaVM not JNIEnv.
category: JNI
keywords: attachcurrentthread, jnienv
aliases: jni threading, jni, native method, javap, registernatives, loi jni
tools: cmake-build,gradle-build
risk: high
---

# Jni threading

## When to use
Use this skill for **JNI** tasks involving: attachcurrentthread, jnienv.

## Triage first
Cross-check exact Java method signatures against C/C++ extern "C" symbols and RegisterNatives tables.

## Workflow
1. Cache JavaVM not JNIEnv.
2. Attach native threads.
3. Detach before exit.

## Watch out
FindClass using system loader on native threads.

## Guardrails
Always check pending exceptions after JNI calls and release every local ref, string, and array pointer.

## Verify
Callback from a new thread.

## Recommended tools
cmake-build,gradle-build
