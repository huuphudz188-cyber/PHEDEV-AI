---
name: ts-generics
description: Ts generics (TypeScript) — constrain type parameters.
category: TypeScript
keywords: typescript generic
aliases: ts generics, typescript, ts, tsconfig, type error, loi typescript
tools: tsc,npm-test,npm-lint,npm-build
risk: low
---

# Ts generics

## When to use
Use this skill for **TypeScript** tasks involving: typescript generic.

## Triage first
Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.

## Workflow
1. Constrain type parameters.
2. Let inference work.
3. Avoid needless generics.

## Watch out
Unsafe defaults to any.

## Guardrails
Prefer unknown + runtime validation over any or unsafe type assertions.

## Verify
Type-level tests.

## Recommended tools
tsc,npm-test,npm-lint,npm-build
