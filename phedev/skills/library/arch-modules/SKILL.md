---
name: arch-modules
description: Arch modules (Architecture Design) — group by responsibility.
category: Architecture Design
keywords: module boundary, clean architecture, kiến trúc
aliases: arch modules, architecture, design, kien truc, thiet ke, refactor, module, state
tools: find_files,find_symbols,search
risk: medium
---

# Arch modules

## When to use
Use this skill for **Architecture Design** tasks involving: module boundary, clean architecture, kiến trúc.

## Triage first
Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.

## Workflow
1. Group by responsibility.
2. Point dependencies inward.
3. Define small interfaces.

## Watch out
Abstraction before second use.

## Guardrails
Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.

## Verify
A module tests alone.

## Recommended tools
find_files,find_symbols,search
