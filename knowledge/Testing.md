---
tags:
  - group/engineering
  - testing
---

# Testing

## Core ideas

- Tests should describe behavior, not implementation details
- Fast tests encourage frequent runs
- A failing test should point to a specific expectation

## Strategy

- Unit test pure logic
- Integration test boundaries and important flows
- Add end-to-end tests for critical user journeys only

## Practical habits

- Test bug fixes with a regression case
- Use fixtures sparingly and keep them readable
- Prefer deterministic inputs over randomness

## Debugging failing tests

- Read the failure message first
- Check whether the test or the code changed
- Reduce the scenario until the failure is isolated
