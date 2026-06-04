---
tags:
  - group/tools
  - security
  - hardening
  - ops
salt: fe444033e5edd3dd8ec7630d2b625a79
---

# System Hardening

## Core ideas

- Reduce attack surface
- Apply least privilege
- Keep patching boring and regular

## Baseline

- Update packages
- Remove unused services
- Use a firewall
- Disable password SSH login where practical
- Use separate users for separate services
- Keep backups tested
- Monitor auth failures and service crashes

## Linux checks

- Listening ports
- Running services
- Sudoers entries
- File permissions
- SSH configuration
- Cron/systemd timers

## Notes

- Hardening should not break recovery
- Document every non-obvious lock-down choice
