# Task Prompt — Sec command injection

Apply the **Sec command injection** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: leading dash arguments.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. Pass argument arrays.
2. Allow-list commands.
3. Avoid shells.

## Done criteria
Metacharacter tests.
