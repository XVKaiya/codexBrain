---
tags:
  - group/engineering
  - production/networking
  - ops
---

# Networking

## Core ideas

- Latency, bandwidth, and reliability are separate concerns
- Timeouts are required for robust systems
- Retries need backoff and idempotency

## Useful concepts

- DNS
- TCP
- UDP
- TLS
- HTTP
- WebSocket
- gRPC

## Debugging

- Check DNS resolution
- Check reachability
- Check ports and firewalls
- Inspect request and response headers
- Compare client timeout with server timeout

## Tools

- `curl`
- `dig`
- `nc`
- `ss`
- `tcpdump`
