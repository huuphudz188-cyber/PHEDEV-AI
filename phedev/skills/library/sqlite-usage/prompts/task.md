# Task Prompt — Sqlite usage

Apply the **Sqlite usage** (SQL) skill to: {task}

## Required discipline
- Triage: Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.
- Primary pitfall to check first: sharing a connection unsafely across threads.
- Guardrail: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- Tools to prefer: pytest

## Steps
1. Use WAL for concurrency.
2. Set busy timeout.
3. Keep writes short.

## Done criteria
Parallel writers succeed.
