# Task Prompt — Arch modules

Apply the **Arch modules** (Architecture Design) skill to: {task}

## Required discipline
- Triage: Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.
- Primary pitfall to check first: abstraction before second use.
- Guardrail: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- Tools to prefer: find_files,find_symbols,search

## Steps
1. Group by responsibility.
2. Point dependencies inward.
3. Define small interfaces.

## Done criteria
A module tests alone.
