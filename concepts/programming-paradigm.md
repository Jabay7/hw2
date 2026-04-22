# Programming Paradigm

A fundamental style or approach to programming that provides a framework for thinking
about and structuring code. Most modern languages support multiple paradigms.

## Major Paradigms

### Imperative
Describes *how* to do something using statements that change program state.
- Procedural: C, Pascal
- Object-Oriented: Java, C++, Python

### Declarative
Describes *what* to compute, not how.
- Functional: Haskell, F#, Clojure
- Logic: Prolog
- Query: SQL

## Multi-Paradigm Languages

Most practical languages blend paradigms:

| Language   | Paradigms Supported           |
|------------|-------------------------------|
| Python     | OOP, Functional, Imperative   |
| Scala      | OOP, Functional               |
| JavaScript | OOP, Functional, Imperative   |
| Rust       | Imperative, Functional        |

## Choosing a Paradigm

Paradigm choice affects:
- **Code organization** — classes vs. functions vs. rules
- **Testability** — pure functions are easy to test
- **Concurrency** — immutable FP data is thread-safe
- **Expressiveness** — SQL is far more concise than imperative DB traversal
