---
tags:
  - group/architecture
  - performance
  - data
category: architecture
topics:
  - cache invalidation
  - latency
  - storage
---

# Caching

## Purpose

Caching stores reused results closer to the consumer to reduce latency, cost, or load.

## Problems

- Stale data.
- Stampedes.
- Invalidation complexity.
- Memory pressure.
- Inconsistent behavior between cache hit and miss paths.

## Patterns

- Cache-aside.
- Write-through.
- Write-behind.
- Read-through.
- TTL-based expiration.
