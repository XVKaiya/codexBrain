---
tags:
  - group/security
  - security
  - auth
category: security
topics:
  - identity
  - sessions
  - mfa
---

# Authentication

## Definition

Authentication verifies who a principal claims to be. It does not decide what the principal may do; that is [[knowledge/Authorization]].

## Practical notes

- Passwords need slow, salted password hashing such as Argon2id, bcrypt, or scrypt.
- MFA reduces account-takeover risk, especially with phishing-resistant hardware keys.
- Session identifiers must be random, short-lived where appropriate, and revocable.
- Account recovery often becomes the weakest authentication path.

## Related

- [[knowledge/OAuth and OIDC]]
- [[knowledge/Secrets Management]]
- [[knowledge/Cryptographic Hashes]]
