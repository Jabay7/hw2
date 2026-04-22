import asyncio

import pytest

from concept_graph.app import ConceptGraphApp, ConceptListItem, RelListItem


# ---------------------------------------------------------------------------
# ConceptListItem / RelListItem (no TUI required)
# ---------------------------------------------------------------------------

class TestListItems:
    def test_concept_list_item_stores_id(self):
        item = ConceptListItem("algorithm", "Algorithm")
        assert item.concept_id == "algorithm"

    def test_rel_list_item_stores_id(self):
        item = RelListItem("↓ Sorting Algorithm", "sorting-algorithm")
        assert item.concept_id == "sorting-algorithm"


# ---------------------------------------------------------------------------
# App smoke tests (headless Textual run)
# ---------------------------------------------------------------------------

def _run(coro):
    return asyncio.run(coro)


def test_app_loads_graph_on_init():
    app = ConceptGraphApp()
    assert len(app._graph.concepts) > 0


def test_app_starts_and_selects_a_concept():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            return pilot.app.current_concept

    concept_id = _run(run())
    assert concept_id is not None


def test_app_initial_concept_is_first_alphabetically():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            app = pilot.app
            return app.current_concept, app._graph.sorted_concepts()[0].id

    current, first = _run(run())
    assert current == first


def test_app_history_empty_on_start():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            return list(pilot.app._history)

    assert _run(run()) == []


def test_navigate_to_pushes_history():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            app = pilot.app
            concepts = app._graph.sorted_concepts()
            first, second = concepts[0].id, concepts[1].id
            app._navigate_to(second)
            return list(app._history), app.current_concept

    history, current = _run(run())
    assert len(history) == 1
    assert current != history[0]


def test_go_back_restores_previous_concept():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            app = pilot.app
            concepts = app._graph.sorted_concepts()
            first, second = concepts[0].id, concepts[1].id
            original = app.current_concept
            app._navigate_to(second)
            app.action_go_back()
            return app.current_concept, original

    current, original = _run(run())
    assert current == original


def test_go_back_noop_when_history_empty():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            app = pilot.app
            before = app.current_concept
            app.action_go_back()
            return app.current_concept, before

    current, before = _run(run())
    assert current == before


def test_navigate_to_unknown_concept_ignored():
    async def run():
        async with ConceptGraphApp().run_test(headless=True) as pilot:
            app = pilot.app
            before = app.current_concept
            app._navigate_to("does-not-exist")
            return app.current_concept, before

    current, before = _run(run())
    assert current == before
