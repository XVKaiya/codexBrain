---
tags:
  - group/reference
  - tools
  - build
category: reference
topics:
  - make
  - build
  - automation
---

# Make

## Definition

Make executes targets based on dependency rules and timestamps. It is common for build orchestration and simple project automation.

## Practices

- Mark non-file targets as `.PHONY`.
- Keep recipes small and predictable.
- Avoid hiding important environment assumptions.
- Use Make for orchestration, not complex business logic.
