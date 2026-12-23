# Task Prompt — Net framing

Apply the **Net framing** (Network Engineering) skill to: {task}

## Required discipline
- Triage: Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.
- Primary pitfall to check first: trusting the length field.
- Guardrail: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- Tools to prefer: pytest

## Steps
1. Define length and limits.
2. Buffer partial reads.
3. Reset on violation.

## Done criteria
Split and merged packet tests.
