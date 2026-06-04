---
tags:
  - group/engineering
  - cs/concurrency
---

# Concurrency

## Core ideas

- Concurrency is about structure
- Parallelism is about execution
- Shared mutable state creates most hard bugs

## Common hazards

- Race conditions
- Deadlocks
- Starvation
- Priority inversion
- Goroutine or thread leaks

## Practical habits

- Minimize shared state
- Make ownership clear
- Use timeouts and cancellation
- Keep critical sections small

## Debugging

- Reproduce under stress
- Add logging around lock acquire/release
- Use race detectors where available
- Inspect thread or task dumps
