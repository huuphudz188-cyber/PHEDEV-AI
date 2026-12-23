# Task Prompt — Sec dependencies

Apply the **Sec dependencies** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: upgrading without tests.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. Inventory versions.
2. Check advisories.
3. Judge reachability.

## Done criteria
Advisory no longer applies.
