---
tags:
  - group/architecture
  - distributed
category: architecture
topics:
  - events
  - async
  - decoupling
---

# Event-Driven Architecture

## Definition

Event-driven architecture models significant state changes as events that other components can consume asynchronously.

## Benefits

- Loose coupling between producers and consumers.
- Easier fan-out to multiple workflows.
- Natural audit trail for some domains.

## Risks

- Harder debugging.
- Event schema evolution.
- Ordering and duplicate handling.
- Hidden coupling through event meaning.
