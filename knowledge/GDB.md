---
tags:
  - group/reference
  - lowlevel
  - debugging
category: reference
topics:
  - debugger
  - c
  - cpp
---

# GDB

## Useful commands

- `run`: start program.
- `bt`: show backtrace.
- `break`: set breakpoint.
- `next`: step over.
- `step`: step into.
- `print`: inspect expression.
- `info locals`: show local variables.

## Habits

- Rebuild with debug symbols.
- Disable excessive optimization when source-level stepping matters.
- Use watchpoints for unexpected memory changes.
