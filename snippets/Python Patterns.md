---
tags:
  - group/snippets
  - snippet/python
  - lang/python
---

# Python Patterns

## Path handling

```python
from pathlib import Path

root = Path.cwd()
for path in root.rglob("*.py"):
    print(path)
```

## Main function

```python
def main() -> int:
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## Dataclass

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    count: int
```
