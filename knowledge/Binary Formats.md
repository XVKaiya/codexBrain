---
tags:
  - group/reference
  - lowlevel
category: reference
topics:
  - binary
  - serialization
  - files
---

# Binary Formats

## Concerns

- Endianness.
- Alignment and padding.
- Versioning.
- Checksums or integrity fields.
- Length prefixes versus delimiters.
- Compression and encryption layers.

## Review questions

- Can malformed input cause overreads or memory exhaustion?
- Is the parser forward-compatible?
- Are lengths validated before allocation?
