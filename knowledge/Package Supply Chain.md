---
tags:
  - group/security
  - security
  - packages
category: security
topics:
  - dependencies
  - package managers
  - supply chain
---

# Package Supply Chain

## Risks

- Typosquatting and dependency confusion.
- Compromised maintainer accounts.
- Malicious install scripts.
- Unpinned transitive dependencies.
- Abandoned packages with known vulnerabilities.

## Controls

- Prefer lockfiles and reproducible builds.
- Review new dependencies before adding them.
- Disable lifecycle scripts where feasible in high-risk environments.
- Track advisories and update intentionally.
- Separate build credentials from runtime credentials.

## Related

- [[knowledge/Package Managers]]
- [[knowledge/CI CD]]
- [[knowledge/Secrets Management]]
