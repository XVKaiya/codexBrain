---
tags:
  - group/tools
  - tool/ci
  - ops
---

# CI CD

## Core ideas

- CI should catch regressions before humans do
- Pipelines should be reproducible and readable
- Fast feedback beats broad slow feedback for every small change

## Good pipeline stages

- Install dependencies
- Lint
- Unit tests
- Integration tests
- Build artifact
- Deploy or publish

## Common pitfalls

- Flaky tests
- Hidden environment assumptions
- Credentials leaking into logs
- Caches masking dependency problems

## Debugging

- Reproduce the failing command locally
- Compare environment variables
- Check exact dependency versions
- Inspect working directory and generated artifacts
