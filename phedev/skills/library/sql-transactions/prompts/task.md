# Task Prompt — Sql transactions

Apply the **Sql transactions** (SQL) skill to: {task}

## Required discipline
- Triage: Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.
- Primary pitfall to check first: network calls inside transactions.
- Guardrail: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- Tools to prefer: pytest

## Steps
1. Keep transactions short.
2. Lock in a consistent order.
3. Retry serialization failures.

## Done criteria
Concurrent test.
