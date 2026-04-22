# Requirements

## Purpose

Concept Graph is a local terminal application for browsing and navigating a curated graph of computer science and programming concepts. It lets a user explore how concepts relate to one another, read detailed documentation for each concept, and follow connections between them interactively.

## Functional Requirements

### Concept browsing
- Display a sorted, scrollable list of all concepts
- Show a name and short description for each concept

### Search and filtering
- Allow the user to filter the concept list by typing a search string
- Filter should update in real time as the user types
- Pressing Escape clears the filter and restores the full list

### Concept detail view
- Selecting a concept shows its full markdown documentation
- A second tab shows structured metadata (id, description, relationship counts)

### Relationship navigation
- Show outgoing and incoming relationships for the selected concept
- Each relationship displays the relationship type and the linked concept name
- The user can navigate to a linked concept by pressing Enter on it

### Navigation history
- Pressing `b` navigates back to the previously viewed concept
- History is maintained as a stack for the current session

### Keyboard-driven interface
- All interactions are reachable without a mouse
- `/` focuses the search bar
- `Tab` cycles focus between panels
- `q` quits the application

## Non-Functional Requirements

- **Local-only**: no network access required; all data is stored as local files
- **Fast startup**: the full graph loads at launch with no noticeable delay
- **Readable on small terminals**: layout adapts to standard 80-column terminals
- **Python 3.11+**: compatible with any modern Python installation

## Out of Scope

- Editing or adding concepts from within the UI
- Exporting or sharing the graph
- Remote or database-backed data sources
- Authentication or multi-user support
