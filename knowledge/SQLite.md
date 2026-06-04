---
tags:
  - group/data
  - data
  - backend
category: data-ai
topics:
  - embedded databases
  - sql
  - storage
---

# SQLite

## Definition

SQLite is an embedded relational database stored in a single file and linked directly into applications.

## Good fits

- Local application state.
- Prototypes and small services.
- Test databases.
- Edge deployments with limited operational overhead.

## Caveats

- Understand write concurrency limits.
- Use WAL mode when appropriate.
- Keep backups and migrations explicit.
