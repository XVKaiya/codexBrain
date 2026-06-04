---
tags:
  - group/languages
  - lang/go
  - backend
---

# Go

## Core ideas

- Simple control flow is idiomatic
- Errors are values
- Goroutines are cheap, not free

## Practical habits

- Check errors immediately
- Keep packages focused
- Use context for cancellation and request lifetime
- Prefer composition over inheritance-like structures

## Common pitfalls

- Ignored errors
- Goroutine leaks
- Data races on shared state
- Confusing nil interfaces

## Debugging

- Use `go test`
- Use the race detector with `go test -race`
- Inspect stack traces
- Add structured logs at boundaries
