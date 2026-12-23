# Task Prompt — Arch state

Apply the **Arch state** (Architecture Design) skill to: {task}

## Required discipline
- Triage: Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.
- Primary pitfall to check first: shared mutable buffers.
- Guardrail: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- Tools to prefer: find_files,find_symbols,search

## Steps
1. Name the owner of each state.
2. Publish immutable snapshots.
3. Define transitions.

## Done criteria
Concurrent readers see consistency.
