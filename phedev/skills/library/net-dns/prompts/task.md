# Task Prompt — Net dns

Apply the **Net dns** (Network Engineering) skill to: {task}

## Required discipline
- Triage: Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.
- Primary pitfall to check first: stale caches.
- Guardrail: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- Tools to prefer: pytest

## Steps
1. Query the authoritative server.
2. Check record type and TTL.
3. Compare resolvers.

## Done criteria
Dig from two networks.
