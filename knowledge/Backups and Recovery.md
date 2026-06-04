---
tags:
  - group/infrastructure
  - ops
  - storage
category: infrastructure
topics:
  - backups
  - disaster recovery
  - resilience
---

# Backups and Recovery

## Principles

- Backups are only useful if restores are tested.
- Recovery objectives should be explicit: RPO for data loss and RTO for downtime.
- Keep backups isolated from the systems they protect.
- Encrypt backups and control access.

## Review questions

- What data can be lost?
- How long can the service be unavailable?
- Who can restore?
- When was the last restore test?
