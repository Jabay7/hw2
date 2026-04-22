# Linked List

A linear data structure where elements are stored in nodes, each containing a value
and a pointer to the next node (and optionally the previous node).

## Types

- **Singly linked list** — each node points to the next
- **Doubly linked list** — each node points to next and previous
- **Circular linked list** — last node points back to the first

## Operations

| Operation      | Time     |
|----------------|----------|
| Access by index| O(n)     |
| Search         | O(n)     |
| Insert at head | O(1)     |
| Insert at tail | O(1)*    |
| Delete at head | O(1)     |

*O(1) with a tail pointer.

## Vs. Array

| Aspect          | Array  | Linked List |
|-----------------|--------|-------------|
| Random access   | O(1)   | O(n)        |
| Insert/delete at start | O(n) | O(1)   |
| Memory overhead | Low    | Extra pointers |
| Cache locality  | Good   | Poor        |

## Python Example

```python
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
```
