---
tags:
  - group/languages
  - lang/js
  - web
  - frontend
---

# React

## Core ideas

- Components should be predictable and narrowly scoped
- State should live as close as possible to where it is used
- Derived values should usually be computed, not stored

## Useful habits

- Keep props minimal
- Split UI from data-fetching when it improves clarity
- Use stable keys in lists
- Keep side effects isolated in effects or dedicated hooks

## Common pitfalls

- Stale closures in handlers and effects
- Derived state that drifts from source of truth
- Re-render loops from updating state unconditionally

## Debugging

- Inspect props, state, and effect dependencies
- Check whether a component is mounting more often than expected
- Verify controlled vs uncontrolled input behavior
