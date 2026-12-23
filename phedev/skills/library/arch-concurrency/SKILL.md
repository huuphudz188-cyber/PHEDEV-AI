---
name: arch-concurrency
description: Arch concurrency (Architecture Design) — bound every queue.
category: Architecture Design
keywords: concurrency design, queue
aliases: arch concurrency, architecture, design, kien truc, thiet ke, refactor, module, state
tools: find_files,find_symbols,search
risk: medium
---

# Arch concurrency

## When to use
Use this skill for **Architecture Design** tasks involving: concurrency design, queue.

## Triage first
Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.

## Workflow
1. Bound every queue.
2. Define backpressure.
3. Make shutdown explicit.

## Watch out
Unbounded memory growth.

## Guardrails
Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.

## Verify
Overload test.

## Recommended tools
find_files,find_symbols,search
