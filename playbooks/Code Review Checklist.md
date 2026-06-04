---
tags:
  - group/workflows
  - workflow/review
---

# Code Review Checklist

## Correctness

- Does the code solve the stated problem?
- Are edge cases handled?
- Are failure modes explicit?
- Are assumptions documented or obvious?

## Maintainability

- Is naming consistent?
- Is the code scoped to the change?
- Is duplication meaningful or accidental?
- Is the abstraction justified?

## Tests

- Is there coverage for changed behavior?
- Is there a regression test for bug fixes?
- Are tests deterministic?

## Security and operations

- Are inputs validated?
- Are secrets protected?
- Are logs useful without leaking sensitive data?
