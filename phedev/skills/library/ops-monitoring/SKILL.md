---
name: ops-monitoring
description: Ops monitoring (DevOps) — expose health.
category: DevOps
keywords: monitoring, health check, logging
aliases: ops monitoring, devops, docker, ci, github actions, script, powershell, termux, trien khai
tools: compile,pip-check
risk: medium
---

# Ops monitoring

## When to use
Use this skill for **DevOps** tasks involving: monitoring, health check, logging.

## Triage first
Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.

## Workflow
1. Expose health.
2. Log with levels and rotation.
3. Alert on symptoms.

## Watch out
Logging secrets.

## Guardrails
Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.

## Verify
Induced failure is visible.

## Recommended tools
compile,pip-check
