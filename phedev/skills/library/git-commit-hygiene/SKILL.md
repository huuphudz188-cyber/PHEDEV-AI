---
name: git-commit-hygiene
description: Git commit hygiene (Git) — review the staged diff.
category: Git
keywords: commit message
aliases: git commit hygiene, git, commit, branch, merge, rebase, reflog, xung dot, khoi phuc git
tools: search,pytest
risk: medium
---

# Git commit hygiene

## When to use
Use this skill for **Git** tasks involving: commit message.

## Triage first
Inspect status/diff/conflict markers and understand intent on both sides before modifying history.

## Workflow
1. Review the staged diff.
2. Explain why.
3. Exclude generated files.

## Watch out
Committing secrets.

## Guardrails
Never force-push shared branches or leave conflict markers; rerun tests after resolving conflicts.

## Verify
Git diff --cached reviewed.

## Recommended tools
search,pytest
