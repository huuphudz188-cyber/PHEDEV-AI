---
name: ops-docker
description: Ops docker (DevOps) — use a small pinned base.
category: DevOps
keywords: docker, dockerfile, container
aliases: ops docker, devops, ci, github actions, script, powershell, termux, trien khai
tools: compile,pip-check
risk: medium
---

# Ops docker

## When to use
Use this skill for **DevOps** tasks involving: docker, dockerfile, container.

## Triage first
Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.

## Workflow
1. Use a small pinned base.
2. Multi-stage builds.
3. Run as non-root.

## Watch out
Secrets baked into layers.

## Guardrails
Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.

## Verify
Image starts and healthcheck passes.

## Recommended tools
compile,pip-check
