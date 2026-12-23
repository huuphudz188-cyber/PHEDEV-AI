---
name: ops-ci
description: Ops ci (DevOps) — cache safely.
category: DevOps
keywords: ci pipeline, github actions
aliases: ops ci, devops, docker, ci, script, powershell, termux, trien khai
tools: compile,pip-check
risk: medium
---

# Ops ci

## When to use
Use this skill for **DevOps** tasks involving: ci pipeline, github actions.

## Triage first
Inspect scripts, container stages, environment assumptions, health endpoints, and failure/rollback paths.

## Workflow
1. Cache safely.
2. Pin actions.
3. Fail on errors.

## Watch out
Secrets in forked PR runs.

## Guardrails
Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.

## Verify
Pipeline runs from scratch.

## Recommended tools
compile,pip-check
