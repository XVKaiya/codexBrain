---
tags:
  - group/security
  - security
  - web
category: security
topics:
  - xss
  - csrf
  - ssrf
  - injection
---

# Web Security

## Common classes

- XSS: attacker-controlled content executes in another user's browser.
- CSRF: a browser sends an authenticated request the user did not intend.
- SSRF: a server is tricked into making requests to internal or sensitive targets.
- Injection: untrusted input changes the meaning of a command, query, or template.

## Defensive defaults

- Use framework escaping and parameterized queries.
- Set secure cookies with `HttpOnly`, `Secure`, and appropriate `SameSite`.
- Validate redirects and user-controlled URLs.
- Apply authorization checks on every object access.

## Related

- [[knowledge/HTTP]]
- [[knowledge/TLS]]
- [[knowledge/Authentication]]
- [[knowledge/Authorization]]
