---
tags:
  - group/engineering
  - lowlevel
---

# Low-Level Programming

## Core ideas

- Explicit state is easier to reason about than hidden state
- Data layout is part of correctness
- Performance work should start with measurement

## Shared concerns

- Endianness
- Alignment
- Padding and struct layout
- Cache behavior
- Syscall and ABI boundaries

## Practical habits

- Write down ownership and lifetime rules
- Measure before optimizing
- Validate assumptions with tools, not intuition

## Debugging

- Confirm sizes and offsets
- Compare expected layout against actual layout
- Use sanitizers, debuggers, and disassembly when necessary
