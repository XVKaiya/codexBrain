---
tags:
  - group/security
  - security
  - quality
category: security
topics:
  - input validation
  - safe defaults
  - secure design
---

# Secure Coding

## Definition

Secure coding is the practice of reducing exploitable behavior in software by designing clear trust boundaries, validating inputs, limiting privileges, and handling failures safely.

## Checklist

- Validate data at trust boundaries.
- Encode output for the exact target context.
- Keep secrets out of source code, logs, traces, and crash dumps.
- Prefer safe standard-library or maintained framework primitives.
- Treat deserialization, file paths, shell commands, and SQL as high-risk areas.

## Related

- [[knowledge/Security]]
- [[knowledge/Threat Modeling]]
- [[knowledge/Web Security]]
- [[knowledge/Package Supply Chain]]
