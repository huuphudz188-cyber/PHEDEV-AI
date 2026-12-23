---
name: net-udp
description: Net udp (Network Engineering) — handle loss and reorder.
category: Network Engineering
keywords: udp, datagram
aliases: net udp, network, tcp, dns, tls, ssl, http, cors, mang, loi ket noi
tools: pytest
risk: medium
---

# Net udp

## When to use
Use this skill for **Network Engineering** tasks involving: udp, datagram.

## Triage first
Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.

## Workflow
1. Handle loss and reorder.
2. Keep payload under MTU.
3. Authenticate messages.

## Watch out
Assuming delivery.

## Guardrails
Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.

## Verify
Inject drops.

## Recommended tools
pytest
