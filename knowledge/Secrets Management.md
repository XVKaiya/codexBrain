---
tags:
  - group/engineering
  - security
  - opsec
salt: 9424acf59e6026082e90f9c6e5abf3d5
---

# Secrets Management

## Core ideas

- Secrets should be stored, rotated, and scoped deliberately
- Source code is not a secret store
- Logs are not a secret store

## Practical habits

- Use environment variables or a secrets manager for runtime config
- Scope tokens to the minimum permissions needed
- Rotate credentials after exposure
- Prefer short-lived credentials where practical
- Separate development, staging, and production secrets

## Common leak paths

- `.env` committed to git
- shell history
- CI logs
- screenshots
- debug dumps
- browser local storage

## Review questions

- Can this secret be read by code that does not need it?
- Can it be rotated without downtime?
- Would an error message reveal it?
