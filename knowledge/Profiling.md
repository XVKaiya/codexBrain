---
tags:
  - group/reference
  - performance
  - debugging
category: reference
topics:
  - cpu
  - memory
  - latency
---

# Profiling

## Principle

Measure before optimizing. A profiler identifies where time, memory, allocations, or I/O are actually spent.

## Types

- CPU profiling.
- Heap profiling.
- Allocation profiling.
- Lock contention profiling.
- Tracing for distributed latency.

## Workflow

- Reproduce representative load.
- Capture profile.
- Fix the dominant bottleneck.
- Re-measure.
