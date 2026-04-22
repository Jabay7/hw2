# Type System

A set of rules that assigns types to constructs (variables, expressions, functions) in a
programming language, used to reduce bugs, enable tooling, and document intent.

## Dimensions

### Static vs. Dynamic
- **Static** — types are checked at compile time (Java, Rust, C, TypeScript)
- **Dynamic** — types are checked at runtime (Python, JavaScript, Ruby)

### Strong vs. Weak
- **Strong** — operations on incompatible types raise errors (`"1" + 1` → error in Python)
- **Weak** — implicit coercions allowed (`"1" + 1 → "11"` in JavaScript)

### Nominal vs. Structural
- **Nominal** — type identity based on name/declaration (Java)
- **Structural** — type identity based on shape/interface (TypeScript, Go)

## Type Inference

Some statically typed languages infer types without explicit annotations:

```rust
let x = 42;        // Rust infers i32
let s = "hello";   // Rust infers &str
```

```python
# Python has optional type hints (PEP 484), but they're not enforced at runtime
def greet(name: str) -> str:
    return f"Hello, {name}"
```

## Gradual Typing

Languages like Python and JavaScript support **gradual typing** via optional annotations
enforced by external tools (`mypy`, `pyright`, TypeScript compiler).

## Benefits of a Strong Type System

- Catch bugs at compile time rather than runtime
- Enable IDE autocompletion and refactoring
- Serve as machine-checked documentation
- Allow compiler optimizations
