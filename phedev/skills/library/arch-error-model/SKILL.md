---
name: arch-error-model
description: Arch error model (Architecture Design) — classify retryable and fatal.
category: Architecture Design
keywords: error codes, error handling design
aliases: arch error model, architecture, design, kien truc, thiet ke, refactor, module, state
tools: find_files,find_symbols,search
risk: medium
---

# Arch error model

## When to use
Use this skill for **Architecture Design** tasks involving: error codes, error handling design.

## Triage first
Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.

## Workflow
1. Classify retryable and fatal.
2. Carry context.
3. Fail closed.

## Watch out
Swallowing errors.

## Guardrails
Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.

## Verify
Each code has a test.

## Recommended tools
find_files,find_symbols,search
