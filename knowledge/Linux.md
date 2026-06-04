---
tags:
  - group/tools
  - tool/linux
  - ops
---

# Linux

## Core ideas

- Everything important is a process, file descriptor, socket, or filesystem path
- Permissions are part of behavior
- Signals and exit codes communicate process state

## Useful areas

- `/proc`
- `/sys`
- `/etc`
- `/var/log`
- file permissions and ownership
- systemd units

## Debugging

- `ps aux`
- `top` or `htop`
- `lsof`
- `strace`
- `journalctl`
- `dmesg`

## Common issues

- Permission denied
- Port already in use
- Missing shared libraries
- Wrong working directory
- Different environment under systemd
