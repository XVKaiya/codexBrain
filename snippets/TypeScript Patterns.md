---
tags:
  - group/snippets
  - snippet/typescript
  - lang/ts
  - web
---

# TypeScript Patterns

## Discriminated union

```ts
type LoadState<T> =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; error: Error };
```

## Exhaustiveness check

```ts
function assertNever(value: never): never {
  throw new Error(`Unexpected value: ${String(value)}`);
}
```

## Runtime input guard

```ts
function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}
```
