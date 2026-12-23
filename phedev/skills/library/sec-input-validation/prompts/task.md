# Task Prompt — Sec input validation

Apply the **Sec input validation** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: validation only in the client.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. List entry points.
2. Validate type, size and range.
3. Reject rather than repair.

## Done criteria
Malformed input tests.
