---
tags:
  - group/security
  - security
  - auth
category: security
topics:
  - oauth
  - oidc
  - tokens
---

# OAuth and OIDC

## Definition

OAuth 2.0 is an authorization framework for delegated access. OpenID Connect adds an identity layer for login and user claims.

## Practical notes

- Use Authorization Code Flow with PKCE for browser and native clients.
- Validate issuer, audience, expiry, signature, and token type.
- Do not treat access tokens and ID tokens as interchangeable.
- Keep refresh tokens protected and rotate them where possible.

## Related

- [[knowledge/Authentication]]
- [[knowledge/Authorization]]
- [[knowledge/TLS]]
