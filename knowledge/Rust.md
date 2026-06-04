---
tags:
  - group/languages
  - lang/rust
  - lowlevel
---

# Rust

## Core ideas

- Ownership controls lifetime
- Borrowing prevents data races and invalid references
- `Result` and `Option` make failure explicit

## Practical habits

- Start simple before reaching for lifetimes everywhere
- Use `cargo check` often
- Prefer clear enums for states
- Use `clippy` for maintainability feedback

## Common pitfalls

- Fighting the borrow checker because ownership is unclear
- Overusing `clone`
- Confusing `String`, `&str`, `Vec<T>`, and slices
- Hiding errors with `unwrap`

## Debugging

- Make ownership boundaries smaller
- Print types through compiler errors
- Replace complex chains with named intermediate values
