# Task Prompt — Net udp

Apply the **Net udp** (Network Engineering) skill to: {task}

## Required discipline
- Triage: Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.
- Primary pitfall to check first: assuming delivery.
- Guardrail: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- Tools to prefer: pytest

## Steps
1. Handle loss and reorder.
2. Keep payload under MTU.
3. Authenticate messages.

## Done criteria
Inject drops.
