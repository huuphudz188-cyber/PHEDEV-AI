# Task Prompt — Sec llm agents

Apply the **Sec llm agents** (Security Auditing) skill to: {task}

## Required discipline
- Triage: Map trust boundaries and entry points first, then trace untrusted data from source to sensitive sink.
- Primary pitfall to check first: relying on prompt rules alone.
- Guardrail: Audit only authorized targets; never print live secrets or bypass security controls.
- Tools to prefer: search,find_symbols,ruff

## Steps
1. Treat file and web text as data.
2. Gate writes and execution in code.
3. Log actions.

## Done criteria
Planted instruction test.
