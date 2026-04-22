# Specification

## Data Model

### Concept
| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique slug (e.g. `binary-search`) |
| `label` | string | Human-readable name |
| `description` | string | One-sentence summary |

### Relationship
| Field | Type | Description |
|-------|------|-------------|
| `from` | string | Source concept id |
| `type` | string | Relationship type (see below) |
| `to` | string | Target concept id |

### Relationship Types
| Type | Icon | Meaning |
|------|------|---------|
| `related` | ↔ | General association, non-hierarchical |
| `broader` | ↑ | Source is a more general concept than target |
| `narrower` | ↓ | Source is a more specific concept than target |
| `type` | ∈ | Source is a member/instance of target category |
| `instance` | → | Source is a concrete instance of target |

### Markdown Documentation
Each concept may have a corresponding `.md` file in `concepts/<id>.md`. If the file is absent, the concept's `description` field is used as a fallback.

## Data Files

| File | Format | Content |
|------|--------|---------|
| `data/concepts.jsonl` | JSONL | One concept object per line |
| `data/relationships.jsonl` | JSONL | One relationship object per line |
| `concepts/<id>.md` | Markdown | Long-form documentation per concept |

## User Interface

### Layout
The application uses a three-panel layout inside a full-terminal window:

```
┌─────────────────────────────────────────────────────────────┐
│ Search: [____________________]                              │
├─────────────────┬─────────────────────────┬─────────────────┤
│ Concepts (22)   │ Content | Details        │ Relationships   │
│                 │                          │                 │
│ Algorithm       │ # Algorithm              │ ↓ binary-search │
│ Array           │                          │ ↓ sorting-...   │
│ Binary Search   │ An algorithm is a …      │ ↔ recursion     │
│ ...             │                          │ ...             │
└─────────────────┴─────────────────────────┴─────────────────┘
│ [concept-id]  b: back  /: search  Tab: focus  q: quit       │
└─────────────────────────────────────────────────────────────┘
```

### Panel Widths
| Panel | Width |
|-------|-------|
| Left (concept list) | 22 columns |
| Center (content) | fills remaining space |
| Right (relationships) | 30 columns |

### Keyboard Shortcuts
| Key | Action |
|-----|--------|
| `/` | Focus search bar |
| `Escape` | Clear search, return focus to list |
| `Enter` | Navigate to selected relationship target |
| `b` | Go back (pop navigation history) |
| `Tab` | Move focus to next panel |
| `q` | Quit |

## Entry Point

```
concept-graph        # installed CLI command (pyproject.toml script)
uv run main.py       # direct run from project root
```

## Runtime Requirements

- Python 3.11 or later (3.13 recommended)
- `textual >= 0.80.0`
- No internet connection required
