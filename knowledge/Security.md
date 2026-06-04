---
tags:
  - group/engineering
  - security
  - production/security
---

# Security

## Core ideas

- Trust boundaries matter
- Validate input at boundaries
- Secrets must not enter logs or commits

## Common risks

- Injection
- Cross-site scripting
- Cross-site request forgery
- Broken authentication
- Insecure direct object references
- Path traversal
- Server-side request forgery

## Practical habits

- Use parameterized queries
- Escape output in the correct context
- Store passwords with strong password hashing
- Rotate leaked credentials immediately
- Prefer least privilege

## Review questions

- Who controls this input?
- What happens if it is empty, huge, malformed, or hostile?
- Can this expose data across users or tenants?
