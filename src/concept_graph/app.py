"""
Concept Graph TUI — browse concepts and follow relationships.

Layout
------
┌─────────────────────────────────────────────────────────────────────┐
│  Concept Graph                          [q] quit  [/] search  [h] help│
├──────────────┬─────────────────────────────────┬────────────────────┤
│  Concepts    │  Content                        │  Relationships     │
│  (sorted)    │  (markdown)                     │  (outgoing /       │
│              │                                 │   incoming)        │
└──────────────┴─────────────────────────────────┴────────────────────┘
│ Status bar                                                           │
└──────────────────────────────────────────────────────────────────────┘

Keyboard shortcuts
------------------
  ↑ / ↓           Navigate concept list or relationship list
  Tab / Shift+Tab  Switch focus between panels
  Enter            Follow selected relationship (jump to concept)
  /                Focus search box to filter concept list
  Escape           Clear search / return focus to concept list
  b                Go back (pop navigation history)
  q                Quit
"""
from __future__ import annotations

from pathlib import Path

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.reactive import reactive
from textual.widgets import (
    Footer,
    Header,
    Input,
    Label,
    ListItem,
    ListView,
    Markdown,
    Rule,
    Static,
    TabbedContent,
    TabPane,
)

from .store import ConceptGraph, REL_ICONS


def _project_root() -> Path:
    return Path(__file__).parent.parent.parent


# ---------------------------------------------------------------------------
# Custom list items
# ---------------------------------------------------------------------------

class ConceptListItem(ListItem):
    """A ListItem bound to a concept id."""

    def __init__(self, concept_id: str, display_label: str) -> None:
        super().__init__(Label(f" {display_label}"))
        self.concept_id = concept_id


class RelListItem(ListItem):
    """A navigable ListItem bound to a target concept id."""

    def __init__(self, display_label: str, concept_id: str) -> None:
        super().__init__(Label(display_label))
        self.concept_id = concept_id


# ---------------------------------------------------------------------------
# Main App
# ---------------------------------------------------------------------------

class ConceptGraphApp(App):
    CSS_PATH = "app.tcss"

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("slash", "focus_search", "Search", show=True),
        Binding("escape", "clear_search", "Clear", show=False),
        Binding("b", "go_back", "Back"),
        Binding("tab", "focus_next", "Next panel", show=False),
        Binding("shift+tab", "focus_previous", "Prev panel", show=False),
    ]

    current_concept: reactive[str | None] = reactive(None, layout=True)
    search_text: reactive[str] = reactive("")

    def __init__(self) -> None:
        super().__init__()
        root = _project_root()
        self._graph = ConceptGraph.load(root / "data")
        self._concepts_dir = root / "concepts"
        self._history: list[str] = []

    # ------------------------------------------------------------------
    # Compose
    # ------------------------------------------------------------------

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)

        with Horizontal(id="search-bar"):
            yield Input(placeholder="Filter concepts  (press / to focus)", id="search-input")

        with Horizontal(id="main-area"):
            with Vertical(id="left-panel"):
                yield Label("  Concepts")
                yield Rule()
                yield ListView(id="concept-list")

            with Vertical(id="center-panel"):
                with TabbedContent(id="center-tabs"):
                    with TabPane("Content", id="tab-content"):
                        yield Markdown("", id="content-md")
                    with TabPane("Details", id="tab-details"):
                        yield Markdown("", id="details-md")

            with Vertical(id="right-panel"):
                yield Label("  Relationships")
                yield Rule()
                yield ListView(id="rel-list")

        yield Static("", id="status-bar")
        yield Footer()

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_mount(self) -> None:
        self._populate_concept_list()
        concepts = self._graph.sorted_concepts()
        if concepts:
            self.current_concept = concepts[0].id

    # ------------------------------------------------------------------
    # Reactive watchers
    # ------------------------------------------------------------------

    def watch_current_concept(self, concept_id: str | None) -> None:
        if concept_id is None:
            return
        self._refresh_content(concept_id)
        self._refresh_relationships(concept_id)
        self._refresh_details(concept_id)
        self._refresh_status(concept_id)

    def watch_search_text(self, text: str) -> None:
        self._populate_concept_list(filter_text=text)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _populate_concept_list(self, filter_text: str = "") -> None:
        lv = self.query_one("#concept-list", ListView)
        lv.clear()
        lower = filter_text.lower()
        for c in self._graph.sorted_concepts():
            if lower and lower not in c.id.lower() and lower not in c.label.lower():
                continue
            lv.append(ConceptListItem(c.id, c.label))

    def _refresh_content(self, concept_id: str) -> None:
        md_text = self._graph.get_markdown(concept_id, self._concepts_dir)
        self.query_one("#content-md", Markdown).update(md_text)

    def _refresh_relationships(self, concept_id: str) -> None:
        rl = self.query_one("#rel-list", ListView)
        rl.clear()

        outgoing = self._graph.outgoing(concept_id)
        incoming = self._graph.incoming(concept_id)

        if outgoing:
            rl.append(ListItem(Label("[bold]From this concept[/bold]"), disabled=True))
            current_type = None
            for rel in outgoing:
                if rel.type != current_type:
                    current_type = rel.type
                    icon = REL_ICONS.get(rel.type, "•")
                    rl.append(ListItem(Label(f"  [dim]{icon} {rel.type}[/dim]"), disabled=True))
                target = self._graph.concepts.get(rel.to_id)
                label = target.label if target else rel.to_id
                rl.append(RelListItem(f"    → {label}", rel.to_id))

        if incoming:
            if outgoing:
                rl.append(ListItem(Label(""), disabled=True))
            rl.append(ListItem(Label("[bold]To this concept[/bold]"), disabled=True))
            current_type = None
            for rel in incoming:
                if rel.type != current_type:
                    current_type = rel.type
                    icon = REL_ICONS.get(rel.type, "•")
                    rl.append(ListItem(Label(f"  [dim]{icon} {rel.type}[/dim]"), disabled=True))
                source = self._graph.concepts.get(rel.from_id)
                label = source.label if source else rel.from_id
                rl.append(RelListItem(f"    ← {label}", rel.from_id))

        if not outgoing and not incoming:
            rl.append(ListItem(Label("[dim]  (no relationships)[/dim]"), disabled=True))

    def _refresh_details(self, concept_id: str) -> None:
        c = self._graph.concepts.get(concept_id)
        if not c:
            return
        out = self._graph.outgoing(concept_id)
        inc = self._graph.incoming(concept_id)

        def _by_type(rels: list, id_attr: str) -> dict[str, list[str]]:
            grouped: dict[str, list[str]] = {}
            for r in rels:
                peer = self._graph.concepts.get(getattr(r, id_attr))
                display = peer.label if peer else getattr(r, id_attr)
                grouped.setdefault(r.type, []).append(display)
            return grouped

        lines = [
            f"## {c.label}",
            f"**ID:** `{c.id}`",
            "",
            "---",
            "",
            c.description,
            "",
            "---",
            "",
            "### Relationships",
            f"**{len(out)}** outgoing · **{len(inc)}** incoming",
        ]

        if out:
            lines += ["", "**Outgoing:**"]
            for t, labels in sorted(_by_type(out, "to_id").items()):
                lines.append(f"- {REL_ICONS.get(t, '•')} **{t}:** {', '.join(labels)}")

        if inc:
            lines += ["", "**Incoming:**"]
            for t, labels in sorted(_by_type(inc, "from_id").items()):
                lines.append(f"- {REL_ICONS.get(t, '•')} **{t}:** {', '.join(labels)}")

        self.query_one("#details-md", Markdown).update("\n".join(lines))

    def _refresh_status(self, concept_id: str) -> None:
        c = self._graph.concepts.get(concept_id)
        if not c:
            return
        out_count = len(self._graph.outgoing(concept_id))
        in_count = len(self._graph.incoming(concept_id))
        history_info = f"  |  history depth: {len(self._history)}" if self._history else ""
        self.query_one("#status-bar", Static).update(
            f"  {c.id}  |  {out_count} outgoing  •  {in_count} incoming{history_info}"
        )

    def _navigate_to(self, concept_id: str) -> None:
        if concept_id not in self._graph.concepts:
            return
        if self.current_concept and self.current_concept != concept_id:
            self._history.append(self.current_concept)
        self.current_concept = concept_id
        self._sync_list_selection(concept_id)

    def _sync_list_selection(self, concept_id: str) -> None:
        lv = self.query_one("#concept-list", ListView)
        for i, item in enumerate(lv.query(ConceptListItem)):
            if item.concept_id == concept_id:
                lv.index = i
                break

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        item = event.item
        list_id = event.list_view.id

        if list_id == "concept-list" and isinstance(item, ConceptListItem):
            if item.concept_id != self.current_concept:
                self.current_concept = item.concept_id

        elif list_id == "rel-list" and isinstance(item, RelListItem):
            self._navigate_to(item.concept_id)
            self.query_one("#content-md").focus()

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id == "search-input":
            self.search_text = event.value

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "search-input":
            lv = self.query_one("#concept-list", ListView)
            first = next(lv.query(ConceptListItem).__iter__(), None)
            if first:
                self._navigate_to(first.concept_id)
            lv.focus()

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def action_focus_search(self) -> None:
        self.query_one("#search-input", Input).focus()

    def action_clear_search(self) -> None:
        inp = self.query_one("#search-input", Input)
        inp.value = ""
        self.search_text = ""
        self.query_one("#concept-list", ListView).focus()

    def action_go_back(self) -> None:
        if self._history:
            prev = self._history.pop()
            self.current_concept = prev
            self._sync_list_selection(prev)

    def action_quit(self) -> None:
        self.exit()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    ConceptGraphApp().run()


if __name__ == "__main__":
    main()
