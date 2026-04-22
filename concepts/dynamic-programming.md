# Dynamic Programming

An algorithm design technique that solves complex problems by breaking them into
overlapping subproblems and caching (memoizing) their results to avoid redundant work.

## Two Approaches

### Top-Down (Memoization)
Recursively solve subproblems, storing results in a cache.

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

### Bottom-Up (Tabulation)
Iteratively fill a table from base cases up to the target.

```python
def fib(n):
    dp = [0, 1]
    for i in range(2, n + 1):
        dp.append(dp[-1] + dp[-2])
    return dp[n]
```

## When to Apply

A problem is a DP candidate if it has:
1. **Optimal substructure** — optimal solution contains optimal solutions to subproblems
2. **Overlapping subproblems** — the same subproblems are solved multiple times

## Classic Problems

- Fibonacci sequence
- Longest common subsequence
- 0/1 knapsack
- Coin change
- Edit distance
