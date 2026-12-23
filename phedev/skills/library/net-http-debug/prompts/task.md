# Task Prompt — Net http debug

Apply the **Net http debug** (Network Engineering) skill to: {task}

## Required discipline
- Triage: Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.
- Primary pitfall to check first: fixing CORS on the client.
- Guardrail: Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.
- Tools to prefer: pytest

## Steps
1. Inspect request and response headers.
2. Reproduce with curl.
3. Check preflight.

## Done criteria
Browser and curl agree.
