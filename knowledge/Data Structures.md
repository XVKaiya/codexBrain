---
tags:
  - group/engineering
  - cs/data-structures
---

# Data Structures

## Arrays and vectors

- Fast indexed access
- Good cache locality
- Insert/delete in the middle is expensive

## Linked lists

- Cheap splicing when nodes are known
- Poor cache locality
- Usually worse than arrays in real programs

## Hash maps

- Average O(1) lookup
- Need good hashing and equality
- Watch memory overhead

## Trees

- Useful for ordering and hierarchy
- Balanced trees keep operations predictable

## Graphs

- Choose adjacency list for sparse graphs
- Choose matrix for dense graphs or constant-time edge checks
