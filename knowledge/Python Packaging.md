---
tags:
  - group/languages
  - lang/python
  - packages
category: languages
topics:
  - packaging
  - virtual environments
  - dependencies
---

# Python Packaging

## Concepts

- `pyproject.toml` defines build metadata and tool configuration.
- Virtual environments isolate installed packages.
- Lockfiles improve reproducibility when the tool supports them.
- Wheels are built distributions; sdists are source distributions.

## Habits

- Keep runtime and development dependencies separated.
- Pin dependencies for applications, keep libraries compatible within ranges.
- Test the package from a clean environment.

## Related

- [[knowledge/Python]]
- [[knowledge/Package Managers]]
- [[knowledge/Package Supply Chain]]
