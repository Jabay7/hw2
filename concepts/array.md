# Array

A fixed-size sequential collection of elements of the same type stored in contiguous memory.

Arrays are the most fundamental data structure. Elements are accessed by integer index
in O(1) time. The size is typically fixed at creation (in languages like Java and C).

## Operations

| Operation   | Time Complexity |
|-------------|-----------------|
| Access      | O(1)            |
| Search      | O(n)            |
| Insert      | O(n)            |
| Delete      | O(n)            |

## Variants

- **Dynamic array** (e.g., Python `list`, Java `ArrayList`) — resizes automatically
- **Multi-dimensional array** — array of arrays (matrices, grids)
- **Circular buffer** — array treated as a ring for queues

## Example (Python)

```python
nums = [10, 20, 30, 40]
print(nums[2])   # 30
```
