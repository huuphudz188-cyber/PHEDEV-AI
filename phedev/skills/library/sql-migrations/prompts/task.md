# Task Prompt — Sql migrations

Apply the **Sql migrations** (SQL) skill to: {task}

## Required discipline
- Triage: Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.
- Primary pitfall to check first: long table locks.
- Guardrail: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- Tools to prefer: pytest

## Steps
1. Back up first.
2. Make changes reversible or expand-contract.
3. Batch large backfills.

## Done criteria
Run on a copy of data.
