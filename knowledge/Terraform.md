---
tags:
  - group/infrastructure
  - ops
  - cloud
category: infrastructure
topics:
  - infrastructure as code
  - state
  - provisioning
---

# Terraform

## Definition

Terraform manages infrastructure as code by comparing declared configuration with remote state and applying changes through providers.

## Practical notes

- Remote state needs locking and access control.
- Plan output should be reviewed before apply.
- Modules should hide repetition, not obscure ownership.
- Provider versions should be pinned.
- Secrets should not be stored directly in state when avoidable.

## Related

- [[knowledge/Cloud Computing]]
- [[knowledge/CI CD]]
- [[knowledge/Secrets Management]]
