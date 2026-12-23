---
name: sql-migrations
description: Sql migrations (SQL) — back up first.
category: SQL
keywords: database migration, alter table
aliases: sql migrations, sql, database, db, sqlite, postgres, mysql, co so du lieu, truy van cham
tools: pytest
risk: high
---

# Sql migrations

## When to use
Use this skill for **SQL** tasks involving: database migration, alter table.

## Triage first
Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.

## Workflow
1. Back up first.
2. Make changes reversible or expand-contract.
3. Batch large backfills.

## Watch out
Long table locks.

## Guardrails
Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.

## Verify
Run on a copy of data.

## Recommended tools
pytest
