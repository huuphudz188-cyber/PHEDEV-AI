---
name: git-recovery
description: Git recovery (Git) — stop writing.
category: Git
keywords: git reset, lost commit, reflog
aliases: git recovery, git, commit, branch, merge, rebase, xung dot, khoi phuc git
tools: search,pytest
risk: medium
---

# Git recovery

## When to use
Use this skill for **Git** tasks involving: git reset, lost commit, reflog.

## Triage first
Inspect status/diff/conflict markers and understand intent on both sides before modifying history.

## Workflow
1. Stop writing.
2. Find the hash in reflog.
3. Branch from it.

## Watch out
Running gc too early.

## Guardrails
Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.

## Verify
Recovered files match.

## Recommended tools
search,pytest
