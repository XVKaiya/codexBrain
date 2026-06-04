---
tags:
  - group/engineering
  - web
  - frontend
---

# Frontend State

## Core ideas

- State should have one owner
- Derived data should usually not be stored
- Server state and UI state are different categories

## State categories

- form state
- local UI state
- URL state
- server cache state
- global application state

## Common pitfalls

- Duplicated state drifting apart
- Stale async responses overwriting newer data
- Overusing global stores
- Putting cache policy inside components
