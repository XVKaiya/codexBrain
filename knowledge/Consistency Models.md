---
tags:
  - group/architecture
  - distributed
  - data
category: architecture
topics:
  - consistency
  - replication
  - databases
---

# Consistency Models

## Examples

- Strong consistency: reads observe the latest committed write under the model.
- Eventual consistency: replicas converge if no new writes occur.
- Read-your-writes: a user sees their own updates.
- Monotonic reads: later reads do not go backward in observed state.

## Design question

State which consistency property users need for each workflow instead of asking for "consistency" globally.
