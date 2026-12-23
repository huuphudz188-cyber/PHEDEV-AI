# Task Prompt — Sql injection review

Apply the **Sql injection review** (SQL) skill to: {task}

## Required discipline
- Triage: Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.
- Primary pitfall to check first: ORM raw fragments.
- Guardrail: Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.
- Tools to prefer: pytest

## Steps
1. Trace input to query strings.
2. Bind values.
3. Allow-list identifiers.

## Done criteria
Payload tests.
