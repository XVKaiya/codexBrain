---
tags:
  - group/architecture
  - quality
  - engineering
category: architecture
topics:
  - maintainability
  - readability
  - review
---

# Code Quality

## Signals

- Clear names and boundaries.
- Small units with focused responsibility.
- Explicit error handling.
- Tests around important behavior.
- Low surprise for future maintainers.

## Anti-signals

- Hidden global state.
- Boolean parameter piles.
- Copy-paste business rules.
- Framework logic mixed with domain rules.
- Untestable side effects.
