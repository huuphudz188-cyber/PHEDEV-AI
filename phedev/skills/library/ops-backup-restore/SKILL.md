---
name: ops-backup-restore
description: Ops backup restore (DevOps) — define what and how often.
category: DevOps
keywords: backup, restore
aliases: ops backup restore, devops, docker, ci, github actions, script, powershell, termux, trien khai
tools: compile,pip-check
risk: medium
---

# Ops backup restore

## When to use
Use this skill for **DevOps** tasks involving: backup, restore.

## Triage first
Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.

## Workflow
1. Define what and how often.
2. Verify integrity.
3. Practise restore.

## Watch out
Untested backups.

## Guardrails
Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.

## Verify
Restore into an empty directory.

## Recommended tools
compile,pip-check
