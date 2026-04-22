# CLAUDE.md

## Project

**Concept Graph** — a local terminal UI (TUI) for browsing an interconnected graph of computer science and programming concepts.

## Documentation

| Document | Contents |
|----------|----------|
| [docs/requirements.md](docs/requirements.md) | What the app must do; functional and non-functional requirements; scope |
| [docs/specification.md](docs/specification.md) | Data model, file formats, UI layout, keyboard shortcuts, entry points |
| [docs/architecture.md](docs/architecture.md) | Module responsibilities, data flow, dependency graph, key constraints |
| [docs/design.md](docs/design.md) | Layout rationale, interaction model, visual design decisions |

## Project Layout

```
main.py                        entry point
src/concept_graph/
  app.py                       Textual TUI application
  store.py                     in-memory graph (load, query)
  app.tcss                     UI stylesheet
data/
  concepts.jsonl               21 concepts (id, label, description)
  relationships.jsonl          57 directed relationships
concepts/
  <id>.md                      long-form markdown docs per concept
docs/                          project documentation (see table above)
pyproject.toml                 dependencies and CLI entry point
```

## Running the App

```bash
uv run main.py
# or, if installed:
concept-graph
```

## Adding or Editing Content

- **New concept**: add a line to `data/concepts.jsonl` and a matching `concepts/<id>.md`
- **New relationship**: add a line to `data/relationships.jsonl`
- No code changes needed for content-only updates

## Tech Stack

- Python 3.13 (`uv` for dependency management)
- [Textual](https://textual.textualize.io/) `>= 0.80.0` — TUI framework
- No database; all data is local flat files
