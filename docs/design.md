# Design

## Goals

- **Keyboard-first**: every action reachable without a mouse
- **Low friction**: opening the app and arriving at useful content should take seconds
- **Minimal chrome**: the content (concept docs and relationships) should dominate the screen; UI controls stay out of the way

## Layout

The interface is a fixed three-panel dashboard that fills the terminal window.

```
┌──────────────────────────────────────────────────────────────┐
│ Search: [                                                   ] │
├──────────────────┬──────────────────────────┬────────────────┤
│ CONCEPTS         │ Content    | Details      │ RELATIONSHIPS  │
│                  │                           │                │
│ (sorted list)    │ (markdown or metadata)    │ (out + in)     │
│                  │                           │                │
└──────────────────┴──────────────────────────┴────────────────┘
│  status: current concept id    b  /  Tab  q                  │
└──────────────────────────────────────────────────────────────┘
```

**Left panel (22 cols):** sorted, filterable concept list. Acts as the primary navigation index.

**Center panel (fills remaining width):** tabbed view — "Content" shows the full markdown documentation, "Details" shows structured metadata. This is the reading area.

**Right panel (30 cols):** outgoing and incoming relationships for the active concept, each showing the relationship type icon and target label. Pressing Enter on an item navigates there.

**Search bar (top):** single text input. `/` from anywhere focuses it. Filters the left panel list in real time. Escape clears it.

**Status bar (bottom):** shows the current concept id and a compact key reference.

## Interaction Model

Navigation is graph-based, not hierarchical. The user moves between concepts by:

1. Selecting from the sorted list (mouse click or keyboard)
2. Following a relationship in the right panel (Enter)
3. Going back in history (`b`)
4. Searching by name and selecting from filtered results

This mirrors how someone might browse a wiki or a knowledge graph — following links rather than drilling into a tree.

## Visual Design Decisions

**Three columns over a single scrollable page** — concepts, content, and relationships are always visible simultaneously. The user never loses context of where they are in the graph while reading.

**Tabs for Content / Details** — the markdown docs are the primary content; structured metadata is secondary. Tabs keep the center panel uncluttered.

**Relationship icons** (↔ ↑ ↓ ∈ →) — a compact visual cue for relationship type without requiring a text label that would consume column width.

**Dark theme with accent highlights** — readable in a terminal environment; accent colour on scrollbars and selected items provides clear affordance.

## Styling

Defined in `src/concept_graph/app.tcss`. Notable rules:

| Element | Style |
|---------|-------|
| Panel borders | `primary-darken-2` |
| Selected list item | `accent` background |
| Scrollbars | `accent` colour |
| Status bar text | muted / secondary colour |
| Panel labels | uppercase, padded |
