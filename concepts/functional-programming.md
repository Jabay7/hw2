# Functional Programming

A programming paradigm treating computation as the evaluation of mathematical functions,
emphasizing immutability and avoiding shared mutable state.

## Core Concepts

- **Pure functions** — same input always produces same output, no side effects
- **Immutability** — data is not modified; new values are created instead
- **First-class functions** — functions are values that can be passed and returned
- **Higher-order functions** — functions that take or return other functions
- **Referential transparency** — an expression can be replaced by its value

## Key Operations

```python
nums = [1, 2, 3, 4, 5]

# map — transform each element
doubled = list(map(lambda x: x * 2, nums))

# filter — keep matching elements
evens = list(filter(lambda x: x % 2 == 0, nums))

# reduce — fold to a single value
from functools import reduce
total = reduce(lambda acc, x: acc + x, nums)
```

## Languages

- **Pure FP**: Haskell, Elm
- **Multi-paradigm with strong FP support**: Python, JavaScript, Scala, F#, Clojure
- **Hybrid**: Java (lambdas, streams since Java 8), C++ (lambdas)

## Relationship to Recursion

FP relies heavily on recursion in place of loops, since loops imply mutable iteration
variables. Tail-call optimization (TCO) prevents stack overflows in languages that support it.
