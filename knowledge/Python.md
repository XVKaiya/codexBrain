---
tags:
  - group/languages
  - lang/python
  - scripting
---

# Python

## Core ideas

- Readability matters more than cleverness
- Keep functions small and explicit
- Use `pathlib` over string path manipulation

## Useful habits

- Prefer virtual environments for isolated work
- Use `pytest` for tests
- Use `ruff` or `flake8` style checks if the project has them
- Add type hints where they improve clarity

## Common pitfalls

- Mutable default arguments
- Hidden global state
- Mixing data loading, transformation, and I/O in one function

## Debugging

- Reproduce with the smallest possible input
- Add logging or temporary assertions
- Inspect exceptions carefully, especially the traceback chain
