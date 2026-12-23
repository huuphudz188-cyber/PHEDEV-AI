---
name: net-tcp-debug
description: Net tcp debug (Network Engineering) — distinguish refused from timeout.
category: Network Engineering
keywords: connection refused, tcp timeout, socket
aliases: net tcp debug, network, tcp, udp, dns, tls, ssl, http, cors, mang, loi ket noi
tools: pytest
risk: medium
---

# Net tcp debug

## When to use
Use this skill for **Network Engineering** tasks involving: connection refused, tcp timeout, socket.

## Triage first
Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.

## Workflow
1. Distinguish refused from timeout.
2. Check listener and firewall.
3. Capture on your own host.

## Watch out
Assuming one recv returns one message.

## Guardrails
Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.

## Verify
Ss shows the listener.

## Recommended tools
pytest
