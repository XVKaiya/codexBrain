---
tags:
  - group/snippets
  - snippet/bash
  - lang/bash
---

# Bash Patterns

## Strict-ish script header

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'
```

## Argument check

```bash
if [[ $# -lt 1 ]]; then
  printf 'usage: %s <path>\n' "$0" >&2
  exit 2
fi
```

## Safe loop over files

```bash
while IFS= read -r -d '' file; do
  printf '%s\n' "$file"
done < <(find . -type f -print0)
```
