---
tags:
  - group/engineering
  - cs/compilers
  - lowlevel
---

# Compilers

## Core ideas

- Lexing turns text into tokens
- Parsing turns tokens into structure
- Type checking validates meaning
- Code generation emits executable representation

## Useful concepts

- AST
- IR
- SSA
- symbol table
- calling convention
- register allocation
- optimization passes

## Debugging compiler-like code

- Print intermediate representations
- Test tiny inputs
- Separate parse errors from semantic errors
- Keep golden files for generated output when useful
