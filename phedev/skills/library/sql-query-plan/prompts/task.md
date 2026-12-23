# Task Prompt — Sql query plan

Apply the **Sql query plan** (SQL) skill to: {task}

## Required discipline
- Triage: Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.
- Primary pitfall to check first: indexing without measuring.
- Guardrail: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- Tools to prefer: pytest

## Steps
1. Read the actual plan.
2. Find row estimate errors.
3. Index to match filter and sort.

## Done criteria
Compare timing and plan.
