---
name: net-dns
description: Net dns (Network Engineering) — query the authoritative server.
category: Network Engineering
keywords: dns, name resolution
aliases: net dns, network, tcp, udp, tls, ssl, http, cors, mang, loi ket noi
tools: pytest
risk: medium
---

# Net dns

## When to use
Use this skill for **Network Engineering** tasks involving: dns, name resolution.

## Triage first
Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.

## Workflow
1. Query the authoritative server.
2. Check record type and TTL.
3. Compare resolvers.

## Watch out
Stale caches.

## Guardrails
Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.

## Verify
Dig from two networks.

## Recommended tools
pytest
