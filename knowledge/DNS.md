---
tags:
  - group/reference
  - networking
  - protocol
category: reference
topics:
  - dns
  - names
  - resolution
---

# DNS

## Purpose

DNS maps names to records such as IP addresses, mail exchangers, and service metadata.

## Common records

- `A` and `AAAA`: IPv4 and IPv6 addresses.
- `CNAME`: alias to another name.
- `MX`: mail exchange.
- `TXT`: arbitrary text, often verification or policy.
- `NS`: authoritative name servers.

## Operational notes

- TTL controls caching behavior.
- Propagation issues are often cache issues.
- Split-horizon DNS can produce different answers by network.
