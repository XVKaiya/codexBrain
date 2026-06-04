---
tags:
  - group/architecture
  - infrastructure
  - performance
category: architecture
topics:
  - traffic
  - availability
  - scaling
---

# Load Balancing

## Purpose

Load balancing distributes traffic across multiple backends to improve availability, capacity, and maintenance flexibility.

## Concerns

- Health checks.
- Connection draining.
- Session affinity.
- Layer 4 versus Layer 7 routing.
- Failure behavior when all backends are unhealthy.

## Related

- [[knowledge/HTTP]]
- [[knowledge/Kubernetes]]
- [[knowledge/SRE]]
