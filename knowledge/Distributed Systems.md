---
tags:
  - group/architecture
  - distributed
  - architecture
category: architecture
topics:
  - failures
  - consensus
  - replication
---

# Distributed Systems

## Core reality

Distributed systems fail through latency, partial failure, retries, inconsistent clocks, network partitions, overload, and ambiguous success.

## Practices

- Design idempotent operations where retries are expected.
- Set timeouts and budgets.
- Use backpressure instead of unbounded queues.
- Prefer explicit consistency requirements.
- Make state transitions observable.

## Related

- [[knowledge/CAP Theorem]]
- [[knowledge/Consistency Models]]
- [[knowledge/Message Queues]]
