---
tags:
  - group/languages
  - lang/c
  - lowlevel
---

# C

## Core ideas

- Memory management is explicit
- Undefined behavior is a real failure mode
- Keep ownership and lifetime obvious

## Practical habits

- Initialize variables deliberately
- Check every allocation and system call that can fail
- Prefer fixed-width integer types when size matters
- Keep interfaces small and clear

## Common pitfalls

- Buffer overruns
- Use-after-free
- Integer overflow
- Implicit conversions and sign issues

## Debugging

- Compile with warnings enabled
- Use sanitizers when available
- Inspect pointers, lengths, and ownership carefully
