# Task Prompt — Sec path traversal

Apply the **Sec path traversal** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: prefix string comparison.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. Resolve then check containment.
2. Reject absolute and parent paths.
3. Handle symlinks.

## Done criteria
Traversal test cases.
