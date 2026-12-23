---
name: sql-query-plan
description: Sql query plan (SQL) — read the actual plan.
category: SQL
keywords: slow query, explain analyze, query plan
aliases: sql query plan, sql, database, db, sqlite, postgres, mysql, co so du lieu, truy van cham
tools: pytest
risk: high
---

# Sql query plan

## When to use
Use this skill for **SQL** tasks involving: slow query, explain analyze, query plan.

## Triage first
Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.

## Workflow
1. Read the actual plan.
2. Find row estimate errors.
3. Index to match filter and sort.

## Watch out
Indexing without measuring.

## Guardrails
Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.

## Verify
Compare timing and plan.

## Recommended tools
pytest
