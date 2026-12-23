---
name: ts-module-resolution
description: Ts module resolution (TypeScript) — match tsconfig to runtime.
category: TypeScript
keywords: cannot find module, moduleresolution
aliases: ts module resolution, typescript, ts, tsconfig, type error, loi typescript
tools: tsc,npm-test,npm-lint,npm-build
risk: low
---

# Ts module resolution

## When to use
Use this skill for **TypeScript** tasks involving: cannot find module, moduleresolution.

## Triage first
Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.

## Workflow
1. Match tsconfig to runtime.
2. Check paths aliases exist at runtime.
3. Read --traceResolution.

## Watch out
Compile works but runtime fails.

## Guardrails
Prefer unknown + runtime validation over any or unsafe type assertions.

## Verify
Execute the built output.

## Recommended tools
tsc,npm-test,npm-lint,npm-build
