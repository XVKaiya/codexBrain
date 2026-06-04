---
tags:
  - group/languages
  - group/tools
  - lang/bash
  - scripting
---

# Bash

## Core ideas

- Bash is glue code, not a great general-purpose language
- Quote variables by default
- Treat word splitting and globbing as hazards

## Practical habits

- Use `set -euo pipefail` with care
- Prefer arrays over space-separated strings
- Always check what happens with empty variables

## Common pitfalls

- Unquoted expansions
- Pipeline subshell behavior
- Surprising exit codes in compound commands

## Debugging

- Add `set -x` for trace output
- Print commands and variables explicitly
- Simplify the script until the failing line is obvious
