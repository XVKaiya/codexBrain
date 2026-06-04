---
tags:
  - group/tools
  - tool/build
---

# Build Systems

## Core ideas

- A build should be reproducible
- Inputs and outputs should be explicit
- Incremental builds depend on correct dependency tracking

## Common tools

- `make`
- `cmake`
- `ninja`
- `npm`
- `pnpm`
- `cargo`
- `go build`

## Debugging builds

- Clean only when needed
- Print the exact compiler command
- Check include paths, library paths, and environment variables
- Verify generated files are up to date

## C/C++ flags

- `-Wall -Wextra -Wpedantic`
- `-g`
- `-O0` for debugging
- `-O2` for normal optimized builds
- `-fsanitize=address,undefined`
