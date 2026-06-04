---
tags:
  - group/engineering
  - engineering/errors
---

# Error Handling

## Core ideas

- Errors should preserve cause and context
- User-facing errors and internal errors are different
- Failures at boundaries should be explicit

## Practical habits

- Do not swallow errors silently
- Keep retry logic bounded
- Prefer typed or structured errors where useful
- Include enough context to debug without leaking secrets

## Common mistakes

- Turning all errors into strings too early
- Retrying non-idempotent operations
- Treating validation errors as internal failures
- Masking root causes
