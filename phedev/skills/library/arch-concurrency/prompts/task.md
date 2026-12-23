# Task Prompt — Arch concurrency

Apply the **Arch concurrency** (Architecture Design) skill to: {task}

## Required discipline
- Triage: Map existing modules, dependency direction, state ownership, and failure boundaries before proposing changes.
- Primary pitfall to check first: unbounded memory growth.
- Guardrail: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- Tools to prefer: find_files,find_symbols,search

## Steps
1. Bound every queue.
2. Define backpressure.
3. Make shutdown explicit.

## Done criteria
Overload test.
