---
name: arch-state
description: Arch state (Architecture Design) — name the owner of each state.
category: Architecture Design
keywords: state management, immutable snapshot
aliases: arch state, architecture, design, kien truc, thiet ke, refactor, module, state
tools: find_files,find_symbols,search
risk: medium
---

# Arch state

## When to use
Use this skill for **Architecture Design** tasks involving: state management, immutable snapshot.

## Triage first
Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.

## Workflow
1. Name the owner of each state.
2. Publish immutable snapshots.
3. Define transitions.

## Watch out
Shared mutable buffers.

## Guardrails
Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.

## Verify
Concurrent readers see consistency.

## Recommended tools
find_files,find_symbols,search
