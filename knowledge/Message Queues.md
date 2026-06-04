---
tags:
  - group/architecture
  - group/data
  - distributed
category: architecture
topics:
  - queues
  - async
  - messaging
---

# Message Queues

## Purpose

Message queues decouple producers and consumers, buffer load, and enable asynchronous processing.

## Design concerns

- Delivery semantics: at-most-once, at-least-once, or effectively-once.
- Ordering guarantees.
- Retry and dead-letter handling.
- Idempotent consumers.
- Backpressure under load.

## Related

- [[knowledge/Distributed Systems]]
- [[knowledge/Streaming Systems]]
- [[knowledge/Error Handling]]
