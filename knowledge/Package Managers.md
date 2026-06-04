---
tags:
  - group/tools
  - packages
  - distro
  - linux
salt: cd5f8b487efa8491f77ff94d3da752ba
---

# Package Managers

## Common managers

- Debian/Ubuntu: `apt`
- Fedora/RHEL: `dnf`
- Arch: `pacman`
- openSUSE: `zypper`
- NixOS/Nix: `nix`
- macOS: `brew`

## Practical habits

- Prefer official repositories for system packages
- Pin versions when reproducibility matters
- Avoid random install scripts for privileged setup
- Track what was installed manually
- Keep dev dependencies separate from runtime dependencies

## Risk notes

- Package repositories are trust roots
- Third-party repos can weaken update guarantees
- Curl-to-shell installers need review before execution
- Global language package installs can conflict with project environments
