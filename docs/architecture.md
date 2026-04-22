# Architecture

## Overview

Concept Graph follows a simple three-layer architecture: a data layer (files), a store layer (in-memory graph), and a UI layer (Textual TUI).

```
┌─────────────────────────────────────┐
│  UI Layer  —  src/concept_graph/app.py  │
│  ConceptGraphApp (Textual App)      │
│  • 3-panel layout                   │
│  • Reactive state: current_concept, │
│    search_text                      │
│  • Navigation history stack         │
└────────────────┬────────────────────┘
                 │ calls
┌────────────────▼────────────────────┐
│  Store Layer  —  store.py           │
│  ConceptGraph                       │
│  • concepts: Dict[id, Concept]      │
│  • edges_out: Dict[id, List[Rel]]   │
│  • edges_in:  Dict[id, List[Rel]]   │
│  • sorted_concepts()                │
│  • outgoing() / incoming()          │
│  • get_markdown()                   │
└────────────────┬────────────────────┘
                 │ reads at startup
┌────────────────▼────────────────────┐
│  Data Layer  —  flat files          │
│  data/concepts.jsonl                │
│  data/relationships.jsonl           │
│  concepts/<id>.md                   │
└─────────────────────────────────────┘
```

## Module Responsibilities

### `main.py`
Single-line entry point. Imports `ConceptGraphApp` and calls `.main()` (the Textual app runner).

### `src/concept_graph/store.py`
Pure data module — no UI imports.

- **`Concept`** — dataclass: `id`, `label`, `description`
- **`Relationship`** — dataclass: `from_id`, `type`, `to_id`
- **`ConceptGraph`** — aggregates the graph:
  - Loaded once at startup via `ConceptGraph.load(data_dir)`
  - Builds two adjacency dicts (`edges_out`, `edges_in`) for O(1) neighbour lookup
  - `get_markdown(concept_id, concepts_dir)` reads the matching `.md` file or falls back to the description field

### `src/concept_graph/app.py`
All UI logic. Key design decisions:

- **Reactive properties** (`current_concept`, `search_text`) drive panel updates automatically via Textual's reactivity system — no manual refresh calls needed.
- **Navigation history** is a plain Python list used as a stack. `b` pops the top and sets `current_concept` to it.
- **Search** filters the concept list in-memory on every keystroke; it does not re-query the store.
- **Markdown rendering** delegates to Textual's built-in `Markdown` widget; the store simply returns a string.

### `app.tcss`
Textual CSS stylesheet. Defines column widths, colours, borders, and scroll behaviour. Kept separate from Python to allow visual tweaks without touching logic.

## Data Flow

1. App starts → `ConceptGraph.load()` reads both JSONL files, builds the in-memory graph.
2. User selects a concept → `current_concept` reactive updates → left list highlights, center panel fetches markdown from disk, right panel queries `outgoing()` and `incoming()`.
3. User types in search box → `search_text` reactive updates → left list re-filters from the already-loaded sorted concept list.
4. User presses Enter on a relationship → current concept is pushed to history, `current_concept` is set to the target.

## Dependency Graph

```
main.py
  └── concept_graph.app (ConceptGraphApp)
        ├── textual (App, reactive widgets, CSS)
        └── concept_graph.store (ConceptGraph, Concept, Relationship)
              └── stdlib only (dataclasses, pathlib, json)
```

## Key Constraints

- **No persistence of UI state**: navigation history and search are in-memory only; they reset on restart.
- **Read-only data**: the store has no write path; concepts and relationships can only be changed by editing the flat files directly.
- **Single-process**: Textual runs an asyncio event loop; the store is loaded synchronously before the loop starts.
