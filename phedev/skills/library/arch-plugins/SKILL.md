---
name: arch-plugins
description: Arch plugins (Architecture Design) — define a stable contract.
category: Architecture Design
keywords: plugin system, extensibility
aliases: arch plugins, architecture, design, kien truc, thiet ke, refactor, module, state
tools: find_files,find_symbols,search
risk: medium
---

# Arch plugins

## When to use
Use this skill for **Architecture Design** tasks involving: plugin system, extensibility.

## Triage first
Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.

## Workflow
1. Define a stable contract.
2. Version it.
3. Isolate failures.

## Watch out
Plugins mutating core state.

## Guardrails
Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.

## Verify
Add one without core edits.

## Recommended tools
find_files,find_symbols,search
