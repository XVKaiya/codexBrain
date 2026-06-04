---
tags:
  - group/engineering
  - architecture
---

# System Design

## Core ideas

- Start with requirements and constraints
- Optimize for the bottleneck that matters
- Favor simple architectures until scale forces complexity

## Questions to ask

- What is the workload?
- What latency and reliability are required?
- What can fail, and how should it fail?
- What needs to be observed in production?

## Common tradeoffs

- Simplicity vs flexibility
- Consistency vs availability
- Latency vs throughput
- Build vs buy

## Notes

- Draw the data flow before choosing tools
- Identify stateful components early
- Plan for retries, timeouts, and backpressure
