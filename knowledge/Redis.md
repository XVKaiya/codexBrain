---
tags:
  - group/data
  - data
  - cache
category: data-ai
topics:
  - caching
  - queues
  - in-memory data
---

# Redis

## Definition

Redis is an in-memory data store commonly used for caching, counters, ephemeral coordination, and lightweight queue patterns.

## Practices

- Set TTLs for cache entries.
- Define eviction policy intentionally.
- Avoid using cache as the only source of critical truth.
- Monitor memory usage and persistence settings.

## Related

- [[knowledge/Caching]]
- [[knowledge/Message Queues]]
- [[knowledge/Backups and Recovery]]
