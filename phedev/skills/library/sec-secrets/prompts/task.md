# Task Prompt — Sec secrets

Apply the **Sec secrets** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: deleting from HEAD only.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. Scan for known patterns.
2. Move to environment or vault.
3. Rotate exposed keys.

## Done criteria
Scanner is clean and key rotated.
