---
tags:
  - group/engineering
  - opsec
  - security
  - privacy
aliases:
  - operational security
salt: bf82767976b63be8bc72ccf0947e3d84
---

# OpSec

## Core ideas

- OpSec is about reducing unnecessary exposure
- Threat model before adding rituals
- Compartmentalization limits blast radius
- Convenience and security always trade off somewhere

## Defensive habits

- Separate personal, work, and experimental identities
- Use password managers and unique credentials
- Enable hardware-backed MFA where possible
- Keep devices updated
- Minimize public metadata
- Treat logs, screenshots, and commits as data leaks

## Developer-specific risks

- Secrets in git history
- Tokens in shell history
- Leaky crash reports or debug logs
- Reusing SSH keys across unrelated contexts
- Installing untrusted packages or extensions

## Boundaries

- Stay legal
- Get authorization before testing systems
- Keep notes focused on defense, privacy, and resilience
