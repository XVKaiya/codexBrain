---
tags:
  - group/architecture
  - architecture
category: architecture
topics:
  - boundaries
  - dependency direction
  - application design
---

# Clean Architecture

## Principle

Business rules should not depend on frameworks, databases, or delivery mechanisms. Dependencies should point inward toward stable domain behavior.

## Practical shape

- Domain model for core concepts.
- Application services for use cases.
- Ports or interfaces for external capabilities.
- Adapters for databases, HTTP, queues, and UI.

## Tradeoff

This structure helps when complexity is real. It can become ceremony for small applications.
