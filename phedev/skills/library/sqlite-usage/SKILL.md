---
name: sqlite-usage
description: Sqlite usage (SQL) — use WAL for concurrency.
category: SQL
keywords: sqlite, database is locked
aliases: sqlite usage, sql, database, db, postgres, mysql, co so du lieu, truy van cham
tools: pytest
risk: high
---

# Sqlite usage

## When to use
Use this skill for **SQL** tasks involving: sqlite, database is locked.

## Triage first
Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.

## Workflow
1. Use WAL for concurrency.
2. Set busy timeout.
3. Keep writes short.

## Watch out
Sharing a connection unsafely across threads.

## Guardrails
Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.

## Verify
Parallel writers succeed.

## Recommended tools
pytest
