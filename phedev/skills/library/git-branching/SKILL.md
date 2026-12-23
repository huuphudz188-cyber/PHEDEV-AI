---
name: git-branching
description: Git branching (Git) — branch per change.
category: Git
keywords: git branch, merge strategy
aliases: git branching, git, commit, branch, merge, rebase, reflog, xung dot, khoi phuc git
tools: search,pytest
risk: medium
---

# Git branching

## When to use
Use this skill for **Git** tasks involving: git branch, merge strategy.

## Triage first
Inspect status/diff/conflict markers and understand intent on both sides before modifying history.

## Workflow
1. Branch per change.
2. Keep commits focused.
3. Rebase only unshared work.

## Watch out
Force pushing shared branches.

## Guardrails
Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.

## Verify
History builds at each commit.

## Recommended tools
search,pytest
