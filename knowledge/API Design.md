---
tags:
  - group/engineering
  - engineering/api
  - backend
---

# API Design

## Core ideas

- Make the common case easy
- Prefer explicit contracts over implicit behavior
- Keep naming consistent across endpoints and payloads

## Good properties

- Stable response shapes
- Clear error messages
- Predictable pagination and filtering
- Idempotent operations when possible

## Common pitfalls

- Overloaded endpoints
- Inconsistent error formats
- Leaking internal implementation details

## Notes

- Document inputs, outputs, and failure modes
- Define what is required, optional, and nullable
- Version when changes would break consumers
