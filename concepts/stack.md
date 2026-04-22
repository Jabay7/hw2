# Stack

A linear data structure that follows the **LIFO** (Last-In, First-Out) principle.
The last element pushed is the first one popped.

## Core Operations

| Operation | Description                    | Time |
|-----------|--------------------------------|------|
| push(x)   | Add element to the top         | O(1) |
| pop()     | Remove and return top element  | O(1) |
| peek()    | View top element without removing | O(1) |
| is_empty()| Check if stack is empty        | O(1) |

## Implementations

A stack can be implemented with an **array** (dynamic array) or **linked list**.
Python's built-in `list` works as a stack via `append()` and `pop()`.

```python
stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print(stack.pop())  # 3
print(stack.pop())  # 2
```

## Use Cases

- **Function call stack** — tracks active function calls and local variables
- **Undo/redo** — text editors
- **Expression parsing** — balanced parentheses, infix→postfix conversion
- **DFS traversal** — iterative depth-first search
- **Backtracking** — maze solving, N-Queens

## Relationship to Recursion

Recursive programs implicitly use the call stack. Iterative DFS replaces recursion
by managing an explicit stack data structure.
