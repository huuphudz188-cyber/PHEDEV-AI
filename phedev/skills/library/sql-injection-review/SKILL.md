---
name: sql-injection-review
description: Sql injection review (SQL) — trace input to query strings.
category: SQL
keywords: sql review, parameterized query
aliases: sql injection review, sql, database, db, sqlite, postgres, mysql, co so du lieu, truy van cham
tools: pytest
risk: high
---

# Sql injection review

## When to use
Use this skill for **SQL** tasks involving: sql review, parameterized query.

## Triage first
Inspect schema definitions, indexes, transactions, and query parameter binding before changing SQL.

## Workflow
1. Trace input to query strings.
2. Bind values.
3. Allow-list identifiers.

## Watch out
ORM raw fragments.

## Guardrails
Never interpolate untrusted values into SQL; back up before migrations and keep write locks short.

## Verify
Payload tests.

## Recommended tools
pytest
