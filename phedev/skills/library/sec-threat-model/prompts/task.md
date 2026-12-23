# Task Prompt — Sec threat model

Apply the **Sec threat model** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: ignoring local attackers.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. Draw data flows.
2. Mark trust boundaries.
3. Rank threats and mitigations.

## Done criteria
Each threat has an owner.
