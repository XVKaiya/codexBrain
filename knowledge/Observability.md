---
tags:
  - group/engineering
  - production/observability
  - ops
---

# Observability

## Core ideas

- Logs explain events
- Metrics explain trends
- Traces explain request flow

## Good signals

- Error rate
- Latency percentiles
- Throughput
- Saturation
- Queue depth

## Practical habits

- Log at system boundaries
- Include request IDs
- Avoid logging secrets
- Emit metrics for user-visible failures

## Debugging production

- Start with user impact
- Find first failing boundary
- Compare deploys, config, traffic, and dependency health
