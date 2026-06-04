---
tags:
  - group/security
  - security
  - auth
category: security
topics:
  - access control
  - permissions
  - policy
---

# Authorization

## Definition

Authorization determines whether an authenticated or anonymous principal may perform an action on a resource.

## Models

- RBAC: permissions are grouped by role.
- ABAC: decisions use attributes of users, resources, and context.
- ReBAC: decisions use relationships, such as organization membership or ownership.

## Review questions

- Is the check performed server-side?
- Is the object scoped to the current tenant or owner?
- Can a user change identifiers to access another user's data?
- Are admin paths audited and protected separately?
