---
tags:
  - group/languages
  - lang/ts
  - web
---

# TypeScript

## Core ideas

- Types describe intent and catch mismatches early
- Prefer narrow types over `any`
- Let inference do the work when it stays clear

## Practical habits

- Enable strict mode when possible
- Use unions for closed sets of states
- Model data shapes with interfaces or type aliases consistently

## Common pitfalls

- Overusing `as` to silence the compiler
- Losing type information across generic boundaries
- Treating runtime validation as optional

## Notes

- Types do not exist at runtime
- Validate external input before trusting it
- Keep generated types in sync with the source schema
