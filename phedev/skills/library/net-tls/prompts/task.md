# Task Prompt — Net tls

Apply the **Net tls** (Network Engineering) skill to: {task}

## Required discipline
- Triage: Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.
- Primary pitfall to check first: missing intermediate.
- Guardrail: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- Tools to prefer: pytest

## Steps
1. Check chain, name and dates.
2. Fix the trust store.
3. Never disable verification.

## Done criteria
Openssl s_client verifies.
