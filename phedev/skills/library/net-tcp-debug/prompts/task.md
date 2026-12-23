# Task Prompt — Net tcp debug

Apply the **Net tcp debug** (Network Engineering) skill to: {task}

## Required discipline
- Triage: Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.
- Primary pitfall to check first: assuming one recv returns one message.
- Guardrail: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- Tools to prefer: pytest

## Steps
1. Distinguish refused from timeout.
2. Check listener and firewall.
3. Capture on your own host.

## Done criteria
Ss shows the listener.
