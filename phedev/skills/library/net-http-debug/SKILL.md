---
name: net-http-debug
description: Net http debug (Network Engineering) — inspect request and response headers.
category: Network Engineering
keywords: http error, proxy, cors
aliases: net http debug, network, tcp, udp, dns, tls, ssl, http, mang, loi ket noi
tools: pytest
risk: medium
---

# Net http debug

## When to use
Use this skill for **Network Engineering** tasks involving: http error, proxy, cors.

## Triage first
Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.

## Workflow
1. Inspect request and response headers.
2. Reproduce with curl.
3. Check preflight.

## Watch out
Fixing CORS on the client.

## Guardrails
Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.

## Verify
Browser and curl agree.

## Recommended tools
pytest
