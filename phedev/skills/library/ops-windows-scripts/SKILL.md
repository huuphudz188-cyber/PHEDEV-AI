---
name: ops-windows-scripts
description: Ops windows scripts (DevOps) — quote paths with spaces.
category: DevOps
keywords: powershell, windows script
aliases: ops windows scripts, devops, docker, ci, github actions, script, termux, trien khai
tools: compile,pip-check
risk: medium
---

# Ops windows scripts

## When to use
Use this skill for **DevOps** tasks involving: powershell, windows script.

## Triage first
Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.

## Workflow
1. Quote paths with spaces.
2. Stop on errors.
3. Avoid admin unless needed.

## Watch out
Execution policy blocking.

## Guardrails
Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.

## Verify
Run from another directory.

## Recommended tools
compile,pip-check
