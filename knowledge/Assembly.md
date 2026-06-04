---
tags:
  - group/languages
  - lang/asm
  - lowlevel
---

# Assembly

## Core ideas

- Registers, memory, and flags are the main state
- Control flow is explicit
- Calling conventions matter

## Practical habits

- Track which registers are caller-saved and callee-saved
- Keep stack alignment in mind
- Know where arguments and return values live
- Annotate intent close to the instructions

## Common pitfalls

- Off-by-one errors in addresses
- Confusing signed and unsigned branches
- Clobbering registers accidentally
- Stack misuse

## Debugging

- Single-step through instructions
- Inspect register state after each branch
- Verify ABI assumptions at function boundaries
