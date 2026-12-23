---
name: ts-declaration-files
description: Ts declaration files (TypeScript) — check for bundled types.
category: TypeScript
keywords: d.ts, type declarations
aliases: ts declaration files, typescript, ts, tsconfig, type error, loi typescript
tools: tsc,npm-test,npm-lint,npm-build
risk: low
---

# Ts declaration files

## When to use
Use this skill for **TypeScript** tasks involving: d.ts, type declarations.

## Triage first
Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.

## Workflow
1. Check for bundled types.
2. Augment minimally.
3. Publish types with the package.

## Watch out
Declarations drifting from JS.

## Guardrails
Prefer unknown + runtime validation over any or unsafe type assertions.

## Verify
Compile a consumer sample.

## Recommended tools
tsc,npm-test,npm-lint,npm-build
