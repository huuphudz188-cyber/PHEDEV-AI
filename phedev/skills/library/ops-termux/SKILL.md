---
name: ops-termux
description: Ops termux (DevOps) — install with pkg.
category: DevOps
keywords: termux, android server
aliases: ops termux, devops, docker, ci, github actions, script, powershell, trien khai
tools: compile,pip-check
risk: medium
---

# Ops termux

## When to use
Use this skill for **DevOps** tasks involving: termux, android server.

## Triage first
Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.

## Workflow
1. Install with pkg.
2. Use wake lock for long runs.
3. Expect background killing.

## Watch out
Assuming glibc wheels exist.

## Guardrails
Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.

## Verify
Fresh Termux install.

## Recommended tools
compile,pip-check
