# Task Prompt — Arch error model

Apply the **Arch error model** (Architecture Design) skill to: {task}

## Required discipline
- Triage: Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.
- Primary pitfall to check first: swallowing errors.
- Guardrail: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- Tools to prefer: find_files,find_symbols,search

## Steps
1. Classify retryable and fatal.
2. Carry context.
3. Fail closed.

## Done criteria
Each code has a test.
