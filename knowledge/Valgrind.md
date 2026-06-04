---
tags:
  - group/reference
  - lowlevel
  - debugging
category: reference
topics:
  - memory
  - c
  - cpp
---

# Valgrind

## Purpose

Valgrind tools help find memory errors, leaks, and some performance problems in native programs.

## Common use

- `memcheck` for invalid reads, invalid writes, use-after-free patterns, and leaks.
- Suppression files for known external-library noise.

## Caveats

- Execution is slower under Valgrind.
- Some JITs, custom allocators, or platform features may require extra setup.
