import json
import pytest
from pathlib import Path

from concept_graph.store import ConceptGraph


_CONCEPTS = [
    {"id": "algorithm", "label": "Algorithm", "description": "A step-by-step procedure."},
    {"id": "sorting-algorithm", "label": "Sorting Algorithm", "description": "Sorts items."},
    {"id": "recursion", "label": "Recursion", "description": "A function calling itself."},
]

_RELATIONSHIPS = [
    {"from": "sorting-algorithm", "type": "narrower", "to": "algorithm"},
    {"from": "recursion", "type": "related", "to": "algorithm"},
]


@pytest.fixture
def data_dir(tmp_path):
    (tmp_path / "concepts.jsonl").write_text(
        "\n".join(json.dumps(c) for c in _CONCEPTS) + "\n", encoding="utf-8"
    )
    (tmp_path / "relationships.jsonl").write_text(
        "\n".join(json.dumps(r) for r in _RELATIONSHIPS) + "\n", encoding="utf-8"
    )
    return tmp_path


@pytest.fixture
def graph(data_dir):
    return ConceptGraph.load(data_dir)


@pytest.fixture(scope="session")
def real_graph():
    return ConceptGraph.load(Path(__file__).parent.parent / "data")
