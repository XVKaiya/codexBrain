---
tags:
  - group/infrastructure
  - ops
  - observability
category: infrastructure
topics:
  - logs
  - debugging
  - production
---

# Logging

## Purpose

Logs explain what happened in a system. They are most useful when they include context, stable identifiers, and enough structure to query.

## Practices

- Use structured logs for production systems.
- Include request IDs, actor IDs, and resource IDs when safe.
- Avoid secrets, tokens, passwords, and unnecessary personal data.
- Separate high-cardinality debug detail from normal operational logging.

## Related

- [[knowledge/Observability]]
- [[knowledge/Privacy Hygiene]]
- [[knowledge/Incident Response]]
