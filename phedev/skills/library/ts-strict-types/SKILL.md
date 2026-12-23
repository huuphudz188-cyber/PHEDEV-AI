---
name: ts-strict-types
description: Ts strict types (TypeScript) — enable strict.
category: TypeScript
keywords: strict typescript, tsconfig
aliases: ts strict types, typescript, ts, type error, loi typescript
tools: tsc,npm-test,npm-lint,npm-build
risk: low
---

# Ts strict types

## When to use
Use this skill for **TypeScript** tasks involving: strict typescript, tsconfig.

## Triage first
Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.

## Workflow
1. Enable strict.
2. Replace any with unknown and narrow.
3. Type external data with validators.

## Watch out
Casting instead of validating.

## Guardrails
Prefer unknown + runtime validation over any or unsafe type assertions.

## Verify
Tsc --noEmit passes.

## Recommended tools
tsc,npm-test,npm-lint,npm-build
