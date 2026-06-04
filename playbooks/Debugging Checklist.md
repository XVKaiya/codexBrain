---
tags:
  - group/workflows
  - workflow/debugging
---

# Debugging Checklist

## First pass

- Identify the exact symptom
- Find the first bad output or failing step
- Determine whether the issue is deterministic

## Narrowing

- Reproduce with the smallest input
- Compare expected and actual state
- Check logs, stack traces, and surrounding code

## Common causes

- Incorrect assumptions about data shape
- State that is stale or mutated unexpectedly
- Environment differences
- Missing async handling

## Resolution

- Fix the root cause, not the symptom
- Add a regression test if possible
- Document the failure mode if it is non-obvious
