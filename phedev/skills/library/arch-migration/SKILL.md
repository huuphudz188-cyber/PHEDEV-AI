---
name: arch-migration
description: Arch migration (Architecture Design) — characterise behaviour with tests.
category: Architecture Design
keywords: rewrite, legacy upgrade
aliases: arch migration, architecture, design, kien truc, thiet ke, refactor, module, state
tools: find_files,find_symbols,search
risk: medium
---

# Arch migration

## When to use
Use this skill for **Architecture Design** tasks involving: rewrite, legacy upgrade.

## Triage first
Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.

## Workflow
1. Characterise behaviour with tests.
2. Migrate in slices.
3. Keep rollback.

## Watch out
Big-bang rewrite.

## Guardrails
Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.

## Verify
Old and new outputs match.

## Recommended tools
find_files,find_symbols,search
