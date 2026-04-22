# Hash Table

A data structure that maps keys to values using a hash function, enabling near-constant-time
lookups, insertions, and deletions on average.

## How It Works

1. A **hash function** converts a key into an integer index.
2. The index determines which **bucket** (slot) stores the value.
3. **Collision resolution** handles two keys hashing to the same slot.

## Collision Resolution

- **Chaining** — each bucket holds a linked list of entries
- **Open addressing** — probe for the next empty slot (linear, quadratic, double hashing)

## Average Complexity

| Operation | Average | Worst (many collisions) |
|-----------|---------|-------------------------|
| Lookup    | O(1)    | O(n)                    |
| Insert    | O(1)    | O(n)                    |
| Delete    | O(1)    | O(n)                    |

## Language Built-ins

| Language | Type         |
|----------|--------------|
| Python   | `dict`, `set`|
| Java     | `HashMap`, `HashSet` |
| C++      | `unordered_map` |

## Load Factor

`load_factor = n / capacity`. When it exceeds a threshold (typically 0.75), the table
**rehashes** — doubles in size and re-inserts all entries.
