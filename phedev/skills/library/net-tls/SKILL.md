---
name: net-tls
description: Net tls (Network Engineering) — check chain, name and dates.
category: Network Engineering
keywords: tls, certificate error
aliases: net tls, network, tcp, udp, dns, ssl, http, cors, mang, loi ket noi
tools: pytest
risk: medium
---

# Net tls

## When to use
Use this skill for **Network Engineering** tasks involving: tls, certificate error.

## Triage first
Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.

## Workflow
1. Check chain, name and dates.
2. Fix the trust store.
3. Never disable verification.

## Watch out
Missing intermediate.

## Guardrails
Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.

## Verify
Openssl s_client verifies.

## Recommended tools
pytest
