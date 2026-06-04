---
tags:
  - group/security
  - security
  - crypto
category: security
topics:
  - hashing
  - integrity
  - checksums
---

# Cryptographic Hashes

## Definition

A cryptographic hash maps data to a fixed-size digest and is designed to resist preimages, second preimages, and collisions.

## Practical notes

- Use SHA-256 or SHA-3 families for general integrity checks.
- Use HMAC when authenticity with a shared secret is required.
- Use password hashing algorithms for passwords, not fast hashes.
- MD5 and SHA-1 are obsolete for security-sensitive collision resistance.

## Related

- [[knowledge/Authentication]]
- [[knowledge/Cryptography]]
- [[knowledge/Encoding]]
