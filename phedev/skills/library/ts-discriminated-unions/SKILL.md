---
name: ts-discriminated-unions
description: Ts discriminated unions (TypeScript) — add a literal tag.
category: TypeScript
keywords: discriminated union, exhaustive check
aliases: ts discriminated unions, typescript, ts, tsconfig, type error, loi typescript
tools: tsc,npm-test,npm-lint,npm-build
risk: low
---

# Ts discriminated unions

## When to use
Use this skill for **TypeScript** tasks involving: discriminated union, exhaustive check.

## Triage first
Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.

## Workflow
1. Add a literal tag.
2. Switch exhaustively.
3. Use never for missed cases.

## Watch out
Optional fields modelling states.

## Guardrails
Prefer unknown + runtime validation over any or unsafe type assertions.

## Verify
Adding a variant breaks compile.

## Recommended tools
tsc,npm-test,npm-lint,npm-build
