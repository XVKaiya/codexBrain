---
tags:
  - group/languages
  - lang/sql
  - data
---

# SQL

## Core ideas

- SQL describes sets, not loops
- Indexes speed reads but cost writes
- Query shape matters as much as table shape

## Practical habits

- Use parameterized queries
- Inspect execution plans
- Keep migrations reversible when practical
- Be explicit about transaction boundaries

## Common pitfalls

- N+1 queries
- Missing indexes
- Over-indexing
- Implicit type casts killing index usage
- Ambiguous null semantics

## Debugging

- Run `EXPLAIN`
- Check row counts and cardinality
- Verify indexes match filters and joins
- Test with realistic data volume
