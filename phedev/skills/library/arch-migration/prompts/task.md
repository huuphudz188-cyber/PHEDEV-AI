# Task Prompt — Arch migration

Apply the **Arch migration** (Architecture Design) skill to: {task}

## Required discipline
- Triage: Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.
- Primary pitfall to check first: big-bang rewrite.
- Guardrail: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- Tools to prefer: find_files,find_symbols,search

## Steps
1. Characterise behaviour with tests.
2. Migrate in slices.
3. Keep rollback.

## Done criteria
Old and new outputs match.
