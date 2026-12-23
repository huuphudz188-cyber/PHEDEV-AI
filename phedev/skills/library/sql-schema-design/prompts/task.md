# Task Prompt — Sql schema design

Apply the **Sql schema design** (SQL) skill to: {task}

## Required discipline
- Triage: Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.
- Primary pitfall to check first: storing lists in one column.
- Guardrail: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- Tools to prefer: pytest

## Steps
1. Identify entities and keys.
2. Add constraints.
3. Choose types deliberately.

## Done criteria
Invalid rows are rejected.
