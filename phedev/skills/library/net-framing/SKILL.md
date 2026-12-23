---
name: net-framing
description: Net framing (Network Engineering) — define length and limits.
category: Network Engineering
keywords: framing, message boundary, length prefix
aliases: net framing, network, tcp, udp, dns, tls, ssl, http, cors, mang, loi ket noi
tools: pytest
risk: medium
---

# Net framing

## When to use
Use this skill for **Network Engineering** tasks involving: framing, message boundary, length prefix.

## Triage first
Isolate layer by layer: DNS -> TCP listener/firewall -> TLS chain -> HTTP headers/CORS -> app framing.

## Workflow
1. Define length and limits.
2. Buffer partial reads.
3. Reset on violation.

## Watch out
Trusting the length field.

## Guardrails
Never disable TLS certificate verification as a fix; bound every read buffer and socket timeout.

## Verify
Split and merged packet tests.

## Recommended tools
pytest
