---
tags:
  - group/snippets
  - snippet/c
  - lang/c
  - lowlevel
---

# C Patterns

## Safe allocation shape

```c
T *ptr = malloc(count * sizeof *ptr);
if (ptr == NULL) {
    return -1;
}
```

## Length-aware string handling

```c
int n = snprintf(buf, sizeof buf, "%s", input);
if (n < 0 || (size_t)n >= sizeof buf) {
    return -1;
}
```

## Cleanup label

```c
int rc = -1;
char *buffer = malloc(size);
if (buffer == NULL) {
    goto cleanup;
}

rc = 0;

cleanup:
free(buffer);
return rc;
```
