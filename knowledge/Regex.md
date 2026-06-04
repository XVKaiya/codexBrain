---
tags:
  - group/engineering
  - utility/regex
---

# Regex

## Core ideas

- Regex is good for lexical patterns
- Regex is bad for deeply nested structure
- Anchors and escaping decide correctness

## Useful pieces

- `^` start
- `$` end
- `.` any character except newline
- `*` zero or more
- `+` one or more
- `?` optional or lazy modifier
- `[]` character class
- `()` capture group
- `(?:)` non-capturing group

## Debugging

- Test with matching and non-matching examples
- Anchor when matching the whole string
- Escape user input before constructing regexes
