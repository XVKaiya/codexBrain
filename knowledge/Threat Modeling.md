---
tags:
  - group/engineering
  - security
  - opsec
  - architecture
salt: 5fd9596f063848588f4f15bd4ff95038
---

# Threat Modeling

## Core questions

- What are we protecting?
- Who can attack it?
- What can they do?
- What would hurt most?
- What controls reduce the risk?

## Assets

- user data
- credentials
- infrastructure
- source code
- build pipeline
- reputation and availability

## Common attacker paths

- phishing
- credential reuse
- dependency compromise
- exposed admin panels
- insecure object access
- leaked secrets

## Practical output

- list of risks
- severity and likelihood
- mitigations
- accepted residual risk
- monitoring and response plan
