---
tags:
  - group/languages
  - lang/cpp
  - lowlevel
---

# C++

## Core ideas

- Prefer RAII for resource management
- Let object lifetime encode correctness
- Avoid manual ownership when standard abstractions exist

## Practical habits

- Use smart pointers when ownership is shared or dynamic
- Prefer references for non-null borrow-like relationships
- Keep templates understandable and well-scoped
- Favor standard library facilities over custom helpers

## Common pitfalls

- Object slicing
- Dangling references
- Misuse of move semantics
- Exception safety gaps

## Debugging

- Check constructor and destructor paths
- Watch for lifetime issues around temporaries
- Use compiler warnings and sanitizers aggressively
