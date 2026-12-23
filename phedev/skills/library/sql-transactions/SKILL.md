---
name: sql-transactions
description: Sql transactions (SQL) — keep transactions short.
category: SQL
keywords: isolation level, deadlock
aliases: sql transactions, sql, database, db, sqlite, postgres, mysql, co so du lieu, truy van cham
tools: pytest
risk: high
---

# Sql transactions

## When to use
Use this skill for **SQL** tasks involving: isolation level, deadlock.

## Triage first
Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.

## Workflow
1. Keep transactions short.
2. Lock in a consistent order.
3. Retry serialization failures.

## Watch out
Network calls inside transactions.

## Guardrails
Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.

## Verify
Concurrent test.

## Recommended tools
pytest
