# Python

A dynamically typed, high-level, general-purpose programming language known for its
clean syntax, readability, and vast ecosystem.

## Key Characteristics

- **Dynamically typed** — types are resolved at runtime
- **Interpreted** (CPython) — compiled to bytecode, executed by the Python VM
- **Garbage collected** — reference counting + cyclic GC
- **Multi-paradigm** — supports OOP, functional, and procedural styles
- **Batteries included** — rich standard library

## Hello World

```python
print("Hello, World!")
```

## Ecosystem

| Domain          | Popular Libraries                      |
|-----------------|----------------------------------------|
| Data Science    | NumPy, Pandas, Matplotlib, SciPy       |
| Machine Learning| PyTorch, TensorFlow, scikit-learn      |
| Web             | Django, Flask, FastAPI                 |
| Automation      | Requests, Selenium, Playwright         |
| CLI / TUI       | Click, Typer, Textual, Rich            |
| Testing         | pytest, unittest                       |

## Version Notes

- **Python 2** — end-of-life January 2020; avoid
- **Python 3.10+** — structural pattern matching (`match/case`)
- **Python 3.11+** — significantly faster CPython
- **Python 3.12+** — improved error messages, per-interpreter GIL (PEP 684)

## Package Management

Use **uv** for fast dependency management and virtual environments, or `pip` + `venv`.
