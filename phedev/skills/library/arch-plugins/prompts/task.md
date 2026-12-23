# Task Prompt — Arch plugins

Apply the **Arch plugins** (Architecture Design) skill to: {task}

## Required discipline
- Triage: Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.
- Primary pitfall to check first: plugins mutating core state.
- Guardrail: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- Tools to prefer: find_files,find_symbols,search

## Steps
1. Define a stable contract.
2. Version it.
3. Isolate failures.

## Done criteria
Add one without core edits.
