# Recursion

A technique where a function solves a problem by calling itself on a smaller or simpler
version of the same problem, until it reaches a base case.

## Anatomy of a Recursive Function

```python
def factorial(n):
    if n == 0:          # base case — stops recursion
        return 1
    return n * factorial(n - 1)   # recursive case
```

Every recursive function needs:
1. **Base case(s)** — terminates recursion
2. **Recursive case** — reduces the problem toward the base case

## Call Stack

Each recursive call adds a **stack frame**. Deep recursion can cause a **stack overflow**.

Python's default recursion limit is 1000 (`sys.setrecursionlimit`).

## Tail Recursion

A recursive call is **tail-recursive** if it is the very last operation. Some languages
(e.g., Scheme, Haskell) optimize this into a loop. Python does **not** perform TCO.

## Recursion vs. Iteration

| Aspect        | Recursion            | Iteration         |
|---------------|----------------------|-------------------|
| Readability   | Natural for trees/graphs | Natural for sequences |
| Stack usage   | O(depth)             | O(1)              |
| Performance   | Function call overhead | Faster in practice |

## Classic Uses

- Tree and graph traversal
- Divide-and-conquer (merge sort, quicksort)
- Backtracking (Sudoku, N-Queens)
- Dynamic programming (memoized recursion)
