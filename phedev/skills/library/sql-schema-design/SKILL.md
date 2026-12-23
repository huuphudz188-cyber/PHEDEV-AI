---
name: sql-schema-design
description: Sql schema design (SQL) — identify entities and keys.
category: SQL
keywords: database schema, normalization
aliases: sql schema design, sql, database, db, sqlite, postgres, mysql, co so du lieu, truy van cham
tools: pytest
risk: high
---

# Sql schema design

## When to use
Use this skill for **SQL** tasks involving: database schema, normalization.

## Triage first
Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.

## Workflow
1. Identify entities and keys.
2. Add constraints.
3. Choose types deliberately.

## Watch out
Storing lists in one column.

## Guardrails
Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.

## Verify
Invalid rows are rejected.

## Recommended tools
pytest
