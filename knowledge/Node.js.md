---
tags:
  - group/languages
  - lang/js
  - backend
  - runtime
---

# Node.js

## Core ideas

- The event loop makes blocking work expensive
- Async I/O is normal
- Packages are part of the attack surface

## Practical habits

- Keep dependency count deliberate
- Validate environment variables at startup
- Handle process signals for graceful shutdown
- Avoid unbounded queues

## Common pitfalls

- Blocking CPU work in request paths
- Unhandled promise rejections
- Memory leaks from retained closures
- Version mismatches between local and CI
