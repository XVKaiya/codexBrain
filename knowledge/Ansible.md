---
tags:
  - group/infrastructure
  - ops
category: infrastructure
topics:
  - configuration management
  - automation
  - provisioning
---

# Ansible

## Definition

Ansible automates configuration management and operational tasks over SSH or other connection plugins using declarative playbooks.

## Practical notes

- Keep inventory and secrets separated.
- Prefer idempotent modules over raw shell commands.
- Use roles to package repeatable configuration.
- Test playbooks against disposable hosts or containers.

## Related

- [[knowledge/Linux]]
- [[knowledge/System Hardening]]
- [[knowledge/Release Engineering]]
