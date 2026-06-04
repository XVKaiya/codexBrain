---
tags:
  - group/engineering
  - lowlevel
  - reverse-engineering
---

# Reverse Engineering

## Core ideas

- Work from observable behavior inward
- Identify inputs, outputs, state, and boundaries
- Static and dynamic analysis complement each other

## Practical tools

- disassembler
- debugger
- strings
- hexdump
- strace
- ltrace

## Workflow

- Identify file type and architecture
- Map entry points
- Find interesting strings and imports
- Trace control flow around important behavior
- Validate assumptions dynamically

## Notes

- Calling conventions and ABI details matter
- Packed or obfuscated binaries require a different workflow
