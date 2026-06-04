---
tags:
  - group/engineering
  - performance
  - production/performance
---

# Performance

## Core ideas

- Measure before optimizing
- Optimize the bottleneck that matters
- Keep correctness tests around performance changes

## Common bottlenecks

- Excessive allocation
- Slow queries
- N+1 requests
- Large synchronous work on the main thread
- Poor cache locality
- Lock contention

## Workflow

- Define the metric
- Reproduce the slow path
- Profile
- Change one thing
- Measure again

## Tools

- browser performance profiler
- `perf`
- language-specific profilers
- database query plans
- logs and traces
